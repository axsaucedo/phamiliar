#!/usr/bin/env python3
"""What a program inside a pane of ph can do with the kitty graphics protocol. It fills its pane with text, asks for a picture that
floats, shows what ph answers, and then takes the way ph allows: characters that stand for the picture, which take the text's place.
Drag the ghost with the mouse; words come from the same file as elsewhere; q ends it."""
import base64, fcntl, os, pathlib, re, select, struct, sys, termios, time, tty
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "common"))
import draw
SAY = pathlib.Path(os.environ.get("MASCOT_SAY", draw.HERE.parents[1] / "tmp/say.txt"))
MARKS = [0x305, 0x30D, 0x30E, 0x310, 0x312, 0x33D, 0x33E, 0x33F, 0x346, 0x34A, 0x34B, 0x34C, 0x350, 0x351, 0x352, 0x357, 0x35B, 0x363, 0x364, 0x365, 0x366, 0x367, 0x368, 0x369, 0x36A, 0x36B, 0x36C, 0x36D, 0x36E, 0x36F]
out = lambda s: (sys.stdout.write(s), sys.stdout.flush())

def send(i, im, cols, rows):
    data = base64.b64encode(draw.png(im)).decode()
    for k in range(0, len(data), 4096):
        out(f"\x1b_G{f'a=T,U=1,f=100,i={i},c={cols},r={rows},' if k == 0 else ''}q=2,m={int(k + 4096 < len(data))};{data[k:k + 4096]}\x1b\\")

def cells(i, x, y, cols, rows):
    colour = f"\x1b[38;2;{i >> 16};{i >> 8 & 255};{i & 255}m"
    return "".join(f"\x1b[{y + r + 1};{x + 1}H{colour}" + "".join(f"\U0010EEEE{chr(MARKS[r])}{chr(MARKS[c])}" for c in range(cols)) + "\x1b[0m" for r in range(rows))

was = termios.tcgetattr(0); tty.setraw(0)
rows, cols, w, h = struct.unpack("HHHH", fcntl.ioctl(0, termios.TIOCGWINSZ, bytes(8)))
cw, ch = w // cols or 16, h // rows or 33
out("\x1b[?1049h\x1b[?25l\x1b[?1002h\x1b[?1006h")
side = (10, 5)
at, hold, said = [cols - 14, rows - 7], None, ""
out(f"\x1b_Ga=T,f=24,s=1,v=1,i=9,z=5,C=1;AAAA\x1b\\")
answer = b""
while select.select([0], [], [], 0.5)[0]: answer += os.read(0, 4096)
answer = (re.search(rb"\x1b_G([^\x1b]*)", answer) or [b"", b"nothing"])[1].decode()
send(1, draw.ghost(0, 5 * ch), *side)

def show():
    s = "\x1b[?2026h\x1b[H"
    for r in range(rows):
        line = f"asked for a picture that floats, ph answers: {answer}" if r == 0 else f"{r:3} the quick brown fox jumps over the lazy dog, and nothing of it may be missing"
        s += f"\x1b[{r + 1};1H{line[:cols]}\x1b[K"
    if said:
        im = draw.bubble(said, round(ch * 0.8), 24 * cw)
        c, n = -(-im.width // cw), -(-im.height // ch)
        send(2, im, c, n)
        s += cells(2, max(0, at[0] - c + 3), max(0, at[1] - n), c, n)
    out(s + cells(1, *at, *side) + "\x1b[?2026l")

try:
    show()
    while True:
        if select.select([0], [], [], 0.2)[0]:
            b = os.read(0, 4096)
            if b in (b"q", b"\x03"): break
            for m in re.finditer(rb"\x1b\[<(\d+);(\d+);(\d+)([Mm])", b):
                k, x, y = int(m[1]), int(m[2]) - 1, int(m[3]) - 1
                if m[4] == b"m": hold = None
                elif k == 0 and 0 <= x - at[0] < side[0] and 0 <= y - at[1] < side[1]: hold = (x - at[0], y - at[1])
                elif k & 32 and hold: at = [max(0, min(x - hold[0], cols - side[0])), max(0, min(y - hold[1], rows - side[1]))]
            show()
        new = SAY.read_text().strip() if SAY.exists() else ""
        if new != said: said = new; show()
finally:
    out("\x1b[?1002l\x1b[?1006l\x1b[?25h\x1b[?1049l"); termios.tcsetattr(0, termios.TCSADRAIN, was)
