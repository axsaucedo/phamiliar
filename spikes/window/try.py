"""The macOS window over a Ghostty of our own: it finds it, speaks, is dragged by a hand inside the app, and is measured."""
import os, pathlib, signal, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
front = lambda: subprocess.run("/usr/bin/lsappinfo info -only pid $(/usr/bin/lsappinfo front)", shell=True, capture_output=True, text=True).stdout.strip()
with stage.Stage("w") as s:
    build, text, shell = stage.scene(s)
    s.window()
    before = front()
    m = subprocess.Popen([str(HERE / "run"), "--pid", str(s.gh)], env=os.environ | {"MASCOT_SAY": str(s.say), "MASCOT_TEST": "1"}, stdout=open(s.dir / "mascot.log", "w"), stderr=subprocess.STDOUT)
    try:
        time.sleep(3)
        mine = subprocess.run([stage.tool("winid"), str(m.pid)], capture_output=True, text=True).stdout.split("\n")
        print("its window:", mine[0])
        film = s.film(f"{s.wid},{mine[0].split()[0]}")
        time.sleep(0.8); s.say.write_text("Hi. I float over your panes."); time.sleep(1.5)
        m.send_signal(signal.SIGUSR1); time.sleep(2.2)
        s.say.write_text("p7 needs you: may I run make release?"); time.sleep(2)
        print("film frames", s.filmed(film, out / "window.mp4"))
        print((s.dir / "mascot.log").read_text().strip())
        print("the app in front is the same as before:", front() == before)
        time.sleep(7); a = stage.cpu(m.pid); time.sleep(10); print(f"still: {(stage.cpu(m.pid) - a) * 10:.1f}% of a core")
        s.say.write_text("moving"); a = stage.cpu(m.pid); time.sleep(5); print(f"moving: {(stage.cpu(m.pid) - a) * 20:.1f}% of a core")
        print("memory", int(subprocess.run(["ps", "-o", "rss=", "-p", str(m.pid)], capture_output=True, text=True).stdout) // 1024, "MB")
    finally:
        m.terminate()
