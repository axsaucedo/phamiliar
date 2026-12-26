"""The two routes that ph allows today, in a real window: a program inside a pane, by itself and with e2d, and the popup of ph."""
import json, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
E = [stage.E2D, HERE.parent / "e2d/mascot.js"]
panes = lambda s: json.loads(s.ph("ls", "--json"))
with stage.Stage("p") as s:
    build, text, shell = stage.scene(s)
    s.ph("close", text)
    s.window()
    p = s.ph("new", "--right", build, "-n", "inside", "--", sys.executable, HERE / "inside.py"); s.ph("focus", p); time.sleep(2.5)
    s.say.write_text("p7 needs you: may I run make release?"); time.sleep(1)
    s.shot(out / "inside.png"); print("ph answers:", s.ph("read", p).splitlines()[0])
    # The hand, in cells here, since this program asked ph for no pixels.
    film = s.film(); s.drag((121, 16), (100, 10), 20, 1); time.sleep(0.5)
    print("film frames", s.filmed(film, out / "inside.mp4")); s.shot(out / "inside-dragged.png")
    s.ph("close", p); time.sleep(0.5)
    p = s.ph("new", "--right", build, "-n", "e2d", "--", *E, s.say); s.ph("focus", p); time.sleep(3)
    film = s.film(); time.sleep(0.8)
    s.drag((1950, 515), (1400, 420), 40, 1.3); time.sleep(0.5)
    s.say.write_text("I live in this pane, and I cannot leave it."); time.sleep(1.5)
    s.drag((1400, 420), (600, 420), 40, 1.3); time.sleep(1)
    print("film frames", s.filmed(film, out / "e2d.mp4"))
    s.shot(out / "e2d.png")
    pid = int(subprocess.run(["pgrep", "-f", f"e2d {E[1]} {s.say}"], capture_output=True, text=True).stdout.split()[0])
    time.sleep(8); a, g = stage.cpu(pid), stage.cpu(s.gh); time.sleep(5); print(f"e2d still: {(stage.cpu(pid) - a) * 20:.1f}% of a core, Ghostty {(stage.cpu(s.gh) - g) * 20:.1f}%")
    s.say.write_text("moving"); a, g = stage.cpu(pid), stage.cpu(s.gh); time.sleep(5); print(f"e2d moving: {(stage.cpu(pid) - a) * 20:.1f}% of a core, Ghostty {(stage.cpu(s.gh) - g) * 20:.1f}%")
    print("e2d memory", int(subprocess.run(["ps", "-o", "rss=", "-p", str(pid)], capture_output=True, text=True).stdout) // 1024, "MB")
    s.ph("close", p)
    s.ph("new", "--right", build, "-n", "text", "/bin/sh", "-c", "for i in $(seq 1 60); do echo \"$i  the quick brown fox jumps over the lazy dog, and nothing of it may be missing\"; done; exec cat"); s.ph("focus", shell)
    s.say.write_text("I am a popup of ph.")
    q = s.ph("popup", "--size", "34x34", "--at", "96x92", "--title", "phantom", *E, s.say); time.sleep(2.5)
    s.hand("ls"); time.sleep(0.5)
    s.shot(out / "popup-of-ph.png")
    print("typed 'ls' while it is open; the shell has:", repr(s.ph("read", shell).strip()))
    print("a second popup:", s.ph("popup", "true"))
    print((s.dir / "window.err").read_text())
