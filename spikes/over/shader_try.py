"""Would ph's shader leave the ghost alone if it knew its box? A copy of the two shader files, with one line more, in a window of our own.
The box is fixed here, over the corner where three panes meet; in ph it would be a number that the daemon sends."""
import pathlib, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage
out = pathlib.Path(sys.argv[1])
look = (pathlib.Path.home() / ".ph/ghostty.conf").read_text().splitlines()
for name, patched in (("cut", False), ("whole", True)):
    with stage.Stage("x", [sys.executable, HERE / "over.py"]) as s:
        (s.dir / "place.txt").write_text("970 600")
        s.say.write_text("Three panes meet here.")
        lines = []
        for l in look:
            if l.startswith("custom-shader ="):
                src = pathlib.Path(l.split("=", 1)[1].strip()); to = s.dir / src.name
                code = src.read_text()
                assert code.count("    fragColor = rawA;\n") == 1
                if patched: code = code.replace("    fragColor = rawA;\n", "    fragColor = rawA;\n    if (fragCoord.x > 960.0 && fragCoord.x < 1430.0 && fragCoord.y > 545.0 && fragCoord.y < 775.0) return;\n")
                to.write_text(code); lines.append(f"custom-shader = {to}")
            elif l.startswith(("custom-shader-animation", "env = PH_SHADER")): lines.append(l)
        s.shader = "\n".join(lines) + "\n"
        stage.scene(s); s.window(); time.sleep(1); s.shot(out / f"shader-{name}.png")
