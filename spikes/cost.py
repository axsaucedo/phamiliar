"""What Ghostty costs with the same two quiet panes: without a mascot, and with the wrapper's at rest and moving. 10 s each."""
import pathlib, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage
for name, wrap in (("no mascot", []), ("wrapper", [sys.executable, HERE / "over/over.py"])):
    with stage.Stage("c", wrap) as s:
        build, text, shell = stage.scene(s); s.window(); s.ph("close", build)
        s.say.write_text("p7 needs you"); time.sleep(75)  # ph's own lights rest after a minute
        a = stage.cpu(s.gh); time.sleep(10); print(f"{name}, all at rest: Ghostty {(stage.cpu(s.gh) - a) * 10:.1f}% of a core", flush=True)
        if wrap:
            for i in range(3): s.say.write_text(f"moving {i}"); a = stage.cpu(s.gh) if i == 0 else a; time.sleep(3.4)
            print(f"{name}, ghost moving: Ghostty {(stage.cpu(s.gh) - a) / 10.2 * 100:.1f}% of a core", flush=True)
