#!/usr/bin/env python3
"""Draws the ghost into plugins/phamiliar/ghost/: for each side it flies to four pictures of its wave, and its faces. With them
the cells that each one touches, in shapes.json. Run once, by a python3 with Pillow, and rsvg-convert; what it makes is in git.
The figure is a glider with a wave, as in the branding of ph. It has a clear ground, dark eyes (so that no text shows through them)
and a thin dark rim, so that it stays readable over bright text."""
import json, math, pathlib, re, subprocess
from PIL import Image

OUT, SIDE, WIDE, HIGH = pathlib.Path(__file__).resolve().parents[2] / "plugins/phamiliar/ghost", 200, 10, 5
BODY = "M272 60C352 60 404 120 404 202C404 268 394 324 386 370C381 398 368 414 348 414C322 414 324 382 298 382C272 382 270 418 242 418C214 418 212 386 184 386C158 386 140 414 108 408C86 403 84 386 100 372C130 344 140 280 140 202C140 120 192 60 272 60Z"
LINE = 'fill="none" stroke="#0d0718" stroke-width="15" stroke-linecap="round"'
both = lambda f: f(270) + f(348)
EYES = both(lambda x: f'<ellipse cx="{x}" cy="204" rx="23" ry="40"/>')
FACES = {
    "blink": both(lambda x: f'<path d="M{x - 22} 212h44" {LINE}/>'),
    "happy": both(lambda x: f'<path d="M{x - 24} 218q24 -46 48 0" {LINE}/>') + f'<path d="M286 262q23 30 46 0" {LINE}/>',
    "wow": both(lambda x: f'<ellipse cx="{x}" cy="190" rx="29" ry="46"/>') + '<ellipse cx="309" cy="280" rx="17" ry="23"/>',
    "dizzy": both(lambda x: f'<path d="M{x - 20} 184l40 40M{x + 20} 184l-40 40" {LINE}/>') + f'<path d="M278 272q10 -18 21 0t21 0t21 0" {LINE}/>',
}


def waved(t):
    def move(m):
        x, y = float(m[1]), float(m[2])
        k = min(max((y - 230) / 190, 0), 1)
        k = k * k * (3 - 2 * k)
        turn = 2 * math.pi * (t + x / 420)
        return f"{x + 6 * k * math.cos(turn):.1f} {y + 15 * k * math.sin(turn):.1f}"
    return re.sub(r"(-?[\d.]+) (-?[\d.]+)", move, BODY)


def draw(name, left, t, face):
    wave, side = math.sin(2 * math.pi * t), math.cos(2 * math.pi * t)
    d, turned = waved(t), 'transform="matrix(-1 0 0 1 482 0)"' if left else ""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="16 22 450 450"><defs><linearGradient id="r" gradientUnits="userSpaceOnUse" spreadMethod="reflect" x1="110" y1="90" x2="420" y2="400" gradientTransform="translate({90 * wave:.1f} 0)"><stop offset="0" stop-color="#00b0ff"/><stop offset="0.5" stop-color="#a870ff"/><stop offset="1" stop-color="#ff5e87"/></linearGradient></defs>
<g {turned}><g transform="translate({8 * side:.2f} {10 * wave:.2f}) rotate({12 + 2 * side:.2f} 256 256)"><path d="{d}" fill="#0d0718" stroke="#0d0718" stroke-width="18" stroke-linejoin="round" opacity="0.75"/><path d="{d}" fill="url(#r)"/><g fill="#0d0718">{face}</g></g></g></svg>'''
    out = OUT / f"{name}.png"
    subprocess.run(["rsvg-convert", "-w", str(SIDE), "-o", str(out)], input=svg.encode(), check=True)
    a = Image.open(out).getchannel("A")
    cell = lambda x, y: a.crop((x * SIDE // WIDE, y * SIDE // HIGH, (x + 1) * SIDE // WIDE, (y + 1) * SIDE // HIGH))
    # A corner of a few pale points is not worth a letter.
    return ["".join("#" if sum(cell(x, y).histogram()[60:]) > 12 else "." for x in range(WIDE)) for y in range(HIGH)]


OUT.mkdir(exist_ok=True)
shapes = {}
for side in "rl":
    for i in range(4):
        shapes[f"{side}{i}"] = draw(f"{side}{i}", side == "l", i / 4, EYES)
    for name, face in FACES.items():
        shapes[f"{side}-{name}"] = draw(f"{side}-{name}", side == "l", 0, face)
(OUT / "shapes.json").write_text(json.dumps(shapes, indent=0) + "\n")
