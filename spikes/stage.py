"""A ph and a Ghostty window of our own to try a spike in. Nothing of your own ph is used but its two shader files, which are read.
The window opens behind the others, never in front, and is closed by its process id: also when the script is cut (tools/guard.py),
and after WINDOW_SECS, 300 if not said, which is longer than each trial needs."""
import os, pathlib, shutil, signal, subprocess, sys, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
PH = os.environ.get("PH_BIN") or shutil.which("ph")
E2D = os.environ.get("E2D") or shutil.which("e2d") or "e2d"  # a 2D engine that is not in this repository
CONF = """font-size = 13
background = 000000
macos-titlebar-style = hidden
window-save-state = never
shell-integration = none
confirm-close-surface = false
auto-update = off
quit-after-last-window-closed = true
"""


def tool(name):
    """One of our small Swift programs, built once."""
    b = ROOT / "tmp/bin" / name
    src = HERE / f"tools/{name}.swift"
    if not b.exists() or b.stat().st_mtime < src.stat().st_mtime:
        b.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(b)], check=True)
    return str(b)


for cut in (signal.SIGTERM, signal.SIGHUP): signal.signal(cut, lambda n, _: sys.exit(128 + n))  # so that a finally runs


class Stage:
    def __init__(self, name, wrap=(), cols=130, rows=40, relay=True, plugin=None):
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix=f"ghost-{name}-", dir="/private/tmp"))
        (self.dir / "home/stores").mkdir(parents=True)
        (self.dir / "room").mkdir()
        if plugin:  # as a person would put it there: a link to its folder
            (self.dir / "home/.ph/plugins").mkdir(parents=True)
            (self.dir / "home/.ph/plugins" / plugin.name).symlink_to(plugin)
        self.say = self.dir / "say.txt"
        self.set = {"HOME": self.dir / "home", "PH_SOCK": self.dir / "s", "PH_DIR": self.dir / "home/.ph", "PH_STORES": self.dir / "home/stores", "PH_DEFAULT_CMD": "/bin/sh", "SHELL": "/bin/sh",
                    "PS1": "$ ", "LANG": "en_US.UTF-8", "PATH": "/usr/bin:/bin", "MASCOT_SAY": self.say, "MASCOT_HURRY": os.environ.get("MASCOT_HURRY", "1"),
                    # Nothing of it reaches your screen or your Mac, and there is no phantom in it.
                    "PH_NOTIFY_DRY": self.dir / "banners", "PH_CAFFEINATE": "/usr/bin/true", "PH_NO_PHANTOM": "1", "PH_LOAD_FILE": self.dir / "load", "PH_LOGIN_FILE": self.dir / "login",
                    **({"PH_EDITOR_BIN": os.environ["EDITOR_BIN"]} if "EDITOR_BIN" in os.environ else {}), "MASCOT_PLACE": self.dir / "place.txt", **{k: v for k, v in os.environ.items() if k in ("MASCOT_REST",)}}
        self.set = {k: str(v) for k, v in self.set.items()}
        self.env = self.set | {"TERM": "xterm-ghostty"}
        self.gh, self.wid = None, None
        self.log = open(self.dir / "daemon.err", "w")
        keep = self.dir / "home/.ph" if plugin else self.dir  # ph takes the folder of its layout for its own
        self.daemon = subprocess.Popen([PH, "daemon", self.dir / "s", keep / "layout.json", keep / "log.jsonl"], env=self.env, stdout=self.log, stderr=self.log)
        for _ in range(200):
            if (self.dir / "s").exists(): break
            time.sleep(0.05)
        self.wrap, self.cols, self.rows, self.relay = list(wrap), cols, rows, relay

    def ph(self, *a):
        r = subprocess.run([PH, *map(str, a)], env=self.env, capture_output=True, text=True, timeout=30)
        if r.returncode: print("ph", *a, "->", r.returncode, r.stderr.strip() or r.stdout.strip())
        return r.stdout.strip()

    def window(self):
        run, conf, look = self.dir / "run.sh", self.dir / "ghostty.conf", pathlib.Path(os.environ.get("LOOK") or pathlib.Path.home() / ".ph/ghostty.conf")
        argv = ([sys.executable, HERE / "tools/relay.py", self.dir / "hand"] if self.relay else []) + self.wrap + [PH, "attach"]
        run.write_text("for v in $(env | sed -n 's/^\\(PH_[A-Z_]*\\)=.*/\\1/p'); do [ $v = PH_SHADER ] || unset $v; done\n"
                       + "".join(f"export {k}='{v}'\n" for k, v in self.set.items()) + "exec " + " ".join(f"'{a}'" for a in argv) + f" 2> '{self.dir}/window.err'\n")
        shader = self.shader if hasattr(self, "shader") else "".join(l + "\n" for l in look.read_text().splitlines() if l.startswith(("custom-shader", "env = PH_SHADER"))) if look.exists() else ""
        mine = pathlib.Path(os.environ["EXTRA"]).read_text() if "EXTRA" in os.environ else ""  # more lines for its settings, such as a theme
        conf.write_text(CONF + mine + shader + f"window-width = {self.cols}\nwindow-height = {self.rows}\ncommand = direct:/bin/sh {run}\n")
        subprocess.Popen([sys.executable, HERE / "tools/guard.py", str(os.getpid()), os.environ.get("WINDOW_SECS", "300"), conf, str(self.daemon.pid)], start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["open", "-g", "-n", "-a", "Ghostty", str(self.dir / "room"), "--args", "--config-default-files=false", f"--config-file={conf}"], check=True)
        for _ in range(150):
            time.sleep(0.1)
            pid = subprocess.run(["pgrep", "-f", f"MacOS/ghostty.*{conf}"], capture_output=True, text=True).stdout.split()
            if pid:
                self.gh = int(pid[0])
                out = subprocess.run([tool("winid"), pid[0]], capture_output=True, text=True).stdout.split()
                if out:
                    self.wid = out[0]
                    break
        time.sleep(1.5)
        self.hand("\x1b[I") if self.relay else None  # draw as if it were in front
        return self

    def hand(self, b):
        """What a hand would do, as the terminal would report it. Only with the relay."""
        with open(self.dir / "hand", "ab") as f: f.write(b.encode() if isinstance(b, str) else b)
        time.sleep(0.02)

    def drag(self, a, b, steps=24, secs=0.8):
        self.hand(f"\x1b[<0;{a[0]};{a[1]}M")
        for i in range(1, steps + 1):
            self.hand("\x1b[<32;%d;%dM" % tuple(round(p + (q - p) * i / steps) for p, q in zip(a, b)))
            time.sleep(secs / steps)
        self.hand(f"\x1b[<0;{b[0]};{b[1]}m")

    def place(self): return tuple(int(x) for x in (self.dir / "place.txt").read_text().split())

    def shot(self, out):
        subprocess.run(["screencapture", "-x", "-o", "-l", self.wid, str(out)], check=True, timeout=20)

    def film(self, wid=None):
        """Begin to record one window, and nothing else of the screen. Give what this returns to `filmed`."""
        d = self.dir / "film"
        shutil.rmtree(d, ignore_errors=True)
        p = subprocess.Popen([tool("wincap"), wid or self.wid, "120", str(d)], stdout=subprocess.DEVNULL)
        time.sleep(1.2)
        return p, d

    def filmed(self, film, out, wide=1048):
        p, d = film
        p.send_signal(signal.SIGINT); p.wait(30)
        ts = [float(x) for x in (d / "times.txt").read_text().split()]
        fs = sorted(d.glob("*.jpg"))
        (d / "list.txt").write_text("".join(f"file '{f}'\nduration {max(b - a, 0.001):.4f}\n" for f, a, b in zip(fs, ts, ts[1:] + [ts[-1] + 0.5])))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d / "list.txt"), "-vf", f"fps=30,scale={wide}:-2:flags=lanczos", "-c:v", "libx264", "-crf", "26", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out), "-vf", "fps=12,scale=720:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none:diff_mode=rectangle", str(pathlib.Path(out).with_suffix(".gif"))], check=True)
        shutil.rmtree(d)
        return len(fs)

    def close(self):
        for pid in [self.gh]:
            try: pid and os.kill(pid, signal.SIGTERM)
            except ProcessLookupError: pass
        self.daemon.terminate()
        try: self.daemon.wait(5)
        except subprocess.TimeoutExpired: self.daemon.kill()

    def __enter__(self): return self
    def __exit__(self, *_): self.close()


def scene(s):
    """Three panes that look like work: one that goes on printing, one full of text, one shell."""
    work = "i=0; while :; do i=$((i+1)); printf '   Compiling crate-%03d v0.%d.%d (/shop/crates/crate-%03d)\\n' $i $((i%9)) $((i%5)) $i; sleep 0.4; done"
    text = "clear; for i in $(seq 1 60); do echo \"$i  the quick brown fox jumps over the lazy dog, and nothing of it may be missing\"; done; exec cat"
    a = s.ph("new", "-n", "build", "/bin/sh", "-c", work)
    b = s.ph("new", "--right", a, "-n", "text", "/bin/sh", "-c", text)
    c = s.ph("new", "--below", a, "-n", "shell")
    s.ph("focus", c)
    return a, b, c


def cpu(pid):
    """Seconds of processor time that a process has used."""
    t = subprocess.run(["ps", "-o", "time=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
    m, sec = t.rsplit(":", 1)
    return sum(int(x) * 60 ** (i + 1) for i, x in enumerate(reversed(m.split(":")))) + float(sec)
