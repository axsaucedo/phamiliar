"""Would ph's shader leave the ghost alone if it knew its box? A copy of the two shader files, with one line more, in a window of our own.
The box is fixed here, over the corner where three panes meet; in ph it would be a number that the daemon sends."""
import pathlib, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage
out = pathlib.Path(sys.argv[1])
look = (pathlib.Path.home() / ".ph/ghostty.conf").read_text().splitlines()
BOX = "fragCoord.x > 960.0 && fragCoord.x < 1430.0 && fragCoord.y > 545.0 && fragCoord.y < 775.0"
# The ghost by its colours: how far a pixel is from the way blue, purple, pink. And the ground of the bubble.
COLOUR = """
float toLine(vec3 c, vec3 a, vec3 b) { vec3 d = b - a; return distance(c, a + d * clamp(dot(c - a, d) / dot(d, d), 0.0, 1.0)); }
bool ofGhost(vec3 c) {
    const vec3 A = vec3(0.0, 0.69, 1.0), M = vec3(0.66, 0.44, 1.0), B = vec3(1.0, 0.37, 0.53);
    return min(toLine(c, A, M), toLine(c, M, B)) < 0.14;
}
"""
for name, patched in (("cut", ""), ("whole", BOX), ("colour", BOX + " && ofGhost(rawA.rgb)")):
    with stage.Stage("x", [sys.executable, HERE / "over.py"]) as s:
        (s.dir / "place.txt").write_text("970 600")
        s.say.write_text("Three panes meet here.")
        lines = []
        for l in look:
            if l.startswith("custom-shader ="):
                src = pathlib.Path(l.split("=", 1)[1].strip()); to = s.dir / src.name
                code = src.read_text()
                assert code.count("    fragColor = rawA;\n") == 1
                if patched: code = code.replace("    fragColor = rawA;\n", f"    fragColor = rawA;\n    if ({patched}) return;\n").replace("void mainImage(", COLOUR + "void mainImage(")
                to.write_text(code); lines.append(f"custom-shader = {to}")
            elif l.startswith(("custom-shader-animation", "env = PH_SHADER")): lines.append(l)
        s.shader = "\n".join(lines) + "\n"
        stage.scene(s); s.window(); time.sleep(1); s.shot(out / f"shader-{name}.png")
        s.ph("popup", "--size", "60x50", "/bin/sh", "-c", "echo a popup of ph; exec cat"); time.sleep(1); s.shot(out / f"shader-{name}-popup.png")
