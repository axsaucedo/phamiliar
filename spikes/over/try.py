"""The wrapper in a real window: hover, speak, drag, drop, a popup, a zoom, a tab, tmux inside. Pictures and a film go to the folder given."""
import json, pathlib, shutil, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage
TMUX = shutil.which("tmux") or "tmux"  # wherever it is installed
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
def check(what, ok): print("ok   " if ok else "WRONG", what, flush=True)
with stage.Stage("o", [sys.executable, HERE / "over.py"]) as s:
    build, text, shell = stage.scene(s)
    (s.dir / "place.txt").write_text("1880 1090")
    s.window()
    focused = lambda: next(p["pane"] for p in json.loads(s.ph("ls", "--json")) if p["focused"])
    try:
        film = s.film()
        time.sleep(1)
        s.say.write_text("Hi. I float over your panes."); time.sleep(1.5)
        s.drag((1970, 1180), (1300, 700), 40, 1.3); time.sleep(0.4)
        check("dragged and dropped to %s" % (s.place(),), s.place() == (1880 - 670, 1090 - 480))
        s.shot(out / "dropped.png")
        s.say.write_text("p7 needs you: may I run make release?"); time.sleep(1.2)
        s.drag((1300, 700), (600, 400), 40, 1.3); time.sleep(1)
        print("film frames", s.filmed(film, out / "over.mp4"))
        check("the ghost took the click and the focus stayed", focused() == shell)
        s.hand("\x1b[<0;1500;300M\x1b[<0;1500;300m"); time.sleep(0.4)
        check("a click beside it goes to ph", focused() == text)
        gx, gy = s.place()
        s.hand(f"\x1b[<0;{gx+5};{gy+5}M\x1b[<0;{gx+5};{gy+5}m"); time.sleep(0.4)
        check("a click on its clear corner goes to the pane under it", focused() == build)
        s.ph("popup", "--size", "60x50", "/bin/sh", "-c", "echo a popup of ph; exec cat"); time.sleep(0.8)
        s.shot(out / "popup.png"); s.hand("\x1b[27u"); time.sleep(0.6)
        s.ph("zoom", text); time.sleep(0.6); s.shot(out / "zoom.png"); s.ph("zoom", text, "--off"); time.sleep(0.4)
        (s.dir / "tmux.conf").write_text("set -g status-right ''\n")
        t = s.ph("new", "--no-focus", "-n", "tmux", TMUX, "-L", "mascot-spike", "-f", s.dir / "tmux.conf", "new", "echo tmux inside ph; seq 1 30; exec cat"); s.ph("focus", "tmux"); time.sleep(1)
        s.shot(out / "tab-tmux.png")
        subprocess.run([TMUX, "-L", "mascot-spike", "kill-server"], capture_output=True)
        s.ph("focus", shell); time.sleep(0.5); s.shot(out / "back.png")
        print(subprocess.run([stage.tool("resize"), str(s.gh), "in"], capture_output=True, text=True).stdout.strip()); time.sleep(1); s.shot(out / "smaller.png")
        # What it costs. The panes print twice a second all the while.
        pid = lambda what: int(subprocess.run(["pgrep", "-f", what], capture_output=True, text=True).stdout.split()[0])
        me = pid(f"over.py {stage.PH} attach")
        me = max(int(x) for x in subprocess.run(["pgrep", "-f", f"over/over.py"], capture_output=True, text=True).stdout.split())
        s.ph("close", build)
        for name, prepare in (("still", lambda: time.sleep(8)), ("moving", lambda: None)):
            prepare()
            if name == "moving": s.say.write_text("moving")
            a, g = stage.cpu(me), stage.cpu(s.gh); time.sleep(5)
            print(f"{name}: over.py {(stage.cpu(me)-a)/5*100:.1f}% of a core, Ghostty {(stage.cpu(s.gh)-g)/5*100:.1f}%")
    finally:
        print((s.dir / "window.err").read_text())
