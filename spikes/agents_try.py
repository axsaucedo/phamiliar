"""agents.py against a ph of our own: a row that is blocked, as a plugin's feed would say it, makes the ghost speak, and closing it ends that."""
import json, os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage
with stage.Stage("a", [sys.executable, HERE / "over/over.py"]) as s:
    stage.scene(s); s.window()
    listener = subprocess.Popen([sys.executable, HERE / "agents.py"], env=s.env | {"PH_BIN": stage.PH})
    f = subprocess.Popen([stage.PH, "feed", "demo"], env=s.env, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    tell = lambda **k: (f.stdin.write(json.dumps({"op": "row", "pane": "tests", **k}) + "\n"), f.stdin.flush(), time.sleep(1.2))
    try:
        tell(name="tests", state="blocked", kind="permission", text="may I run make release?", argv=["/bin/cat"]); print("blocked:", repr(s.say.read_text())); s.shot(sys.argv[1])
        tell(state="closed"); print("closed: ", repr(s.say.read_text()))
    finally: f.terminate(); listener.terminate()
