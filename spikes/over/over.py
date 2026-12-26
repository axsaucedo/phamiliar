#!/usr/bin/env python3
"""over.py COMMAND ARGS...: runs a full-screen program such as `ph` and lets the ghost float over it.

It stands between the terminal and the program. All that the program prints goes on unchanged. Between two whole pieces of it
we lay the ghost over the text with the kitty graphics protocol: at any pixel, above the letters, with nothing of them replaced.
Of the mouse we keep what begins on the ghost, and pass on all the rest."""
import base64, fcntl, os, pathlib, pty, re, select, signal, struct, sys, termios, time, tty

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "common"))
import draw

ROOT = HERE.parents[1]
SAY = pathlib.Path(os.environ.get("MASCOT_SAY", ROOT / "tmp/say.txt"))
PLACE = pathlib.Path(os.environ.get("MASCOT_PLACE", ROOT / "tmp/place.txt"))
LOG = pathlib.Path(os.environ["MASCOT_LOG"]) if "MASCOT_LOG" in os.environ else None  # for a test: where it is
FPS, REST = 12, float(os.environ.get("MASCOT_REST", 6))  # it moves for so long after something happened, then stands still
IDS, BUBBLE = 0x2A0000, 0x2A0100  # ph's own pictures begin at 0x500000 and 0x600000

# The last escape sequence of the output, whole or not. What we add may only stand after a whole one.
WHOLE = re.compile(rb"\x1b(\[[0-?]*[ -/]*[@-~]|\][^\x07\x1b]*\x07|[ -/]*[0-OQ-WYZ\\`-~])")
AGAIN = re.compile(rb"\x1b\[[23]?J|\x1b\[\d*[STLM]|\x1bM|\n|\x1b\[\?1049|\x1bc|\x1b_Ga=d")  # after these the terminal may have dropped or moved our picture
MODES = re.compile(rb"\x1b\[\?([\d;]+)([hl])")
MOUSE = re.compile(rb"\x1b\[<(\d+);(-?\d+);(-?\d+)([Mm])")


class Mascot:
    def __init__(self):
        self.n, self.text, self.open = 0, "", True
        self.shown = {}          # number of a picture -> where it is, as the terminal has it
        self.sent = set()
        self.hold = None         # where on the ghost the hand is
        self.moved = False
        self.awake = time.time() + REST
        self.at = None
        self.w = self.h = self.side = 0
        self.size()
        try:
            self.at = tuple(int(x) for x in PLACE.read_text().split())
        except (OSError, ValueError):
            pass
        self.at = self.kept(self.at or (self.w - self.side - 3 * self.cw, self.h - self.side - 3 * self.ch))

    def size(self):
        was = (self.w - self.side, self.h - self.side) if self.at else None
        self.rows, self.cols, w, h = struct.unpack("HHHH", fcntl.ioctl(0, termios.TIOCGWINSZ, bytes(8)))
        self.cw, self.ch = (w // self.cols, h // self.rows) if w and h else (8, 16)
        self.w, self.h, self.side = self.cols * self.cw, self.rows * self.ch, 5 * self.ch
        if was:  # as far across and down as before
            self.at = self.kept(tuple(round(a / max(1, o) * n) for a, o, n in zip(self.at, was, (self.w - self.side, self.h - self.side))))
        # All pictures again, in the new size of a cell, and the old ones away.
        self.sent, self.shown = set(), dict.fromkeys(self.shown)

    def kept(self, at):
        return max(0, min(at[0], self.w - self.side - 1)), max(0, min(at[1], self.h - self.side - 1))

    def hit(self, x, y):
        """Whether a pixel is on the ghost itself and not in its clear corner."""
        x, y = x - self.at[0], y - self.at[1]
        return 0 <= x < self.side and 0 <= y < self.side and draw.ghost(self.n, self.side).getpixel((x, y))[3] > 40

    def say(self, text):
        self.text, self.open, self.awake = text.strip(), True, time.time() + REST
        self.sent.discard(BUBBLE)

    def put(self):
        """The bytes that bring the terminal from what it shows to what it should show."""
        out, want = [], {IDS + self.n: (self.at, 11)}
        if IDS + self.n not in self.sent:
            out.append(self.send(IDS + self.n, draw.ghost(self.n, self.side)))
        if self.text and self.open:
            left = self.at[0] > self.w / 2
            key = (self.text, left)
            if BUBBLE not in self.sent or key != self.key:
                self.key, im = key, draw.bubble(self.text, round(self.ch * 0.8), 26 * self.cw, "right" if left else "left")
                self.bubble = im.size
                out.append(self.send(BUBBLE, im))
                self.shown.pop(BUBBLE, None)
            x = self.at[0] - self.bubble[0] + self.side // 4 if left else self.at[0] + self.side * 3 // 4
            y = self.at[1] - self.bubble[1] + self.side // 6
            want[BUBBLE] = ((max(0, min(x, self.w - self.bubble[0] - 1)), max(0, y)), 10)
        for i, (at, z) in want.items():
            if self.shown.get(i) != at:
                (col, dx), (row, dy) = divmod(at[0], self.cw), divmod(at[1], self.ch)
                out.append(f"\x1b[{row + 1};{col + 1}H\x1b_Ga=p,i={i},p=1,C=1,z={z},X={dx},Y={dy},q=2\x1b\\".encode())
        for i in self.shown.keys() - want.keys():
            out.append(f"\x1b_Ga=d,d=i,i={i},p=1,q=2\x1b\\".encode())
        self.shown = {i: at for i, (at, _) in want.items()}
        if out and LOG:
            LOG.write_text("%d %d %d %d %d %d" % (*self.at, self.side, self.cols, self.rows, BUBBLE in self.shown))
        return b"\x1b[?2026h\x1b7" + b"".join(out) + b"\x1b8\x1b[?2026l" if out else b""

    def send(self, i, im):
        self.sent.add(i)
        data, out = base64.b64encode(draw.png(im)), b""
        for k in range(0, len(data), 4096):
            head = f"a=t,f=100,i={i},q=2,".encode() if k == 0 else b"q=2,"
            out += b"\x1b_G" + head + b"m=%d;" % (k + 4096 < len(data)) + data[k:k + 4096] + b"\x1b\\"
        return out

    def mouse(self, m, fine):
        """One report of the mouse, in pixels. True if it is ours."""
        b, x, y, up = int(m[1]), int(m[2]), int(m[3]), m[4] == b"m"
        if not fine:
            x, y = x * self.cw - self.cw // 2, y * self.ch - self.ch // 2
        if self.hold:
            if up:
                if self.moved:
                    PLACE.parent.mkdir(exist_ok=True)
                    PLACE.write_text("%d %d" % self.at)
                else:
                    self.open = not self.open  # a click without a move
                self.hold = None
            elif b & 32:
                to = self.kept((x - self.hold[0], y - self.hold[1]))
                self.moved |= abs(to[0] - self.at[0]) + abs(to[1] - self.at[1]) > 3
                self.at = to if self.moved else self.at
        elif b == 0 and not up and self.hit(x, y):
            self.hold, self.moved = (x - self.at[0], y - self.at[1]), False
        else:
            return False
        self.awake = time.time() + REST
        return True


def write(fd, b):
    while b:
        b = b[os.write(fd, b):]


def main():
    pid, fd = pty.fork()
    if pid == 0:
        time.sleep(0.05)  # until the size of its terminal is set
        os.execvp(sys.argv[1], sys.argv[1:])
    was, size = termios.tcgetattr(0), lambda: fcntl.ioctl(fd, termios.TIOCSWINSZ, fcntl.ioctl(0, termios.TIOCGWINSZ, bytes(8)))
    size()
    me = Mascot()
    wake_r, wake_w = os.pipe()
    os.set_blocking(wake_w, False)
    signal.set_wakeup_fd(wake_w, warn_on_full_buffer=False)
    signal.signal(signal.SIGWINCH, lambda *_: None)
    SAY.parent.mkdir(exist_ok=True)
    SAY.touch()
    said = os.open(SAY, os.O_RDONLY)
    me.say(SAY.read_text())
    kq = select.kqueue()
    ev = lambda f, what=select.KQ_FILTER_READ, **k: select.kevent(f, what, select.KQ_EV_ADD | select.KQ_EV_CLEAR * (what == select.KQ_FILTER_VNODE), **k)
    kq.control([ev(0), ev(fd), ev(wake_r), ev(said, select.KQ_FILTER_VNODE, fflags=select.KQ_NOTE_WRITE | select.KQ_NOTE_EXTEND | select.KQ_NOTE_ATTRIB)], 0)
    tail, typed, due = b"", b"", 0.0
    # Whether the program wants the mouse, in pixels or in cells, and whether the terminal gives us pixels. We always want those.
    wants_mouse = child_fine = fine = False
    tty.setraw(0)
    try:
        while True:
            now = time.time()
            moving = now < me.awake
            # A whole number of steps a second while it moves, and no timer at all when it rests.
            for e in kq.control([], 8, max(0.0, due - now) if moving else None):
                if e.filter == select.KQ_FILTER_VNODE:
                    me.say(SAY.read_text())
                elif e.ident == wake_r:
                    os.read(wake_r, 64)
                    size()
                    me.size()
                    me.awake = max(me.awake, time.time() + 0.5)
                elif e.ident == fd:
                    try:
                        b = os.read(fd, 1 << 16)
                    except OSError:
                        b = b""
                    if not b:
                        return os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1])
                    for m in MODES.finditer(b):
                        for mode in m[1].split(b";"):
                            on = m[2] == b"h"
                            if mode == b"1016": child_fine = on
                            if mode == b"1006" and on: child_fine = False
                            if mode in (b"1000", b"1002", b"1003"): wants_mouse = on
                            fine = fine and mode not in (b"1006", b"1016")
                    write(1, b)
                    tail = (tail + b)[-(1 << 16):]
                    k = tail.rfind(b"\x1b")
                    tail = tail[k:] if k >= 0 else b""
                    if b"\x1b[?1049" in b or b"\x1bc" in b:
                        me.sent, me.shown = set(), {}  # each of the terminal's two screens has pictures of its own
                    elif AGAIN.search(b):
                        me.shown = dict.fromkeys(me.shown)  # still to be taken away, and to be put again
                elif e.ident == 0:
                    typed += os.read(0, 1 << 16)
                    keep = re.search(rb"\x1b\[<[\d;]*$", typed)  # a report of the mouse in two pieces
                    typed, rest = (typed[:keep.start()], typed[keep.start():]) if keep else (typed, b"")
                    def one(m):
                        if me.mouse(m, True):
                            return b""
                        if child_fine:
                            return m[0]
                        return b"\x1b[<%s;%d;%d%s" % (m[1], int(m[2]) // me.cw + 1, int(m[3]) // me.ch + 1, m[4])
                    write(fd, MOUSE.sub(one, typed) if b"\x1b[<" in typed else typed)
                    typed = rest
            # Not in the middle of something that the program prints.
            if tail and not WHOLE.match(tail):
                continue
            if wants_mouse and not fine:
                write(1, b"\x1b[?1016h")
                fine = True
            now = time.time()
            if now >= due and now < me.awake:
                me.n, due = (me.n + 2) % draw.FRAMES, now + 1 / FPS
            write(1, me.put())
    finally:
        termios.tcsetattr(0, termios.TCSADRAIN, was)


if __name__ == "__main__":
    sys.exit(main())
