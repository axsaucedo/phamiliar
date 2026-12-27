#!/usr/bin/env python3
"""Draws the 24 frames of the ghost into plugins/phamiliar/ghost/. Run once; the frames are in git.
The figure is the owner's choice: candidate A of ph's branding/build.py, with its wave. New here: a clear ground, dark eyes
(so that no text shows through them) and a thin dark rim, so that it stays readable over bright text."""
import math, pathlib, re, subprocess, tempfile

HERE, FRAMES, SIDE = pathlib.Path(__file__).resolve().parent, 24, 320
BODY = "M272 60C352 60 404 120 404 202C404 268 394 324 386 370C381 398 368 414 348 414C322 414 324 382 298 382C272 382 270 418 242 418C214 418 212 386 184 386C158 386 140 414 108 408C86 403 84 386 100 372C130 344 140 280 140 202C140 120 192 60 272 60Z"


def waved(t):
    def move(m):
        x, y = float(m[1]), float(m[2])
        k = min(max((y - 230) / 190, 0), 1)
        k = k * k * (3 - 2 * k)
        turn = 2 * math.pi * (t + x / 420)
        return f"{x + 6 * k * math.cos(turn):.1f} {y + 15 * k * math.sin(turn):.1f}"
    return re.sub(r"(-?[\d.]+) (-?[\d.]+)", move, BODY)


def frame(t):
    wave, side = math.sin(2 * math.pi * t), math.cos(2 * math.pi * t)
    d = waved(t)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="16 22 450 450"><defs><linearGradient id="r" gradientUnits="userSpaceOnUse" spreadMethod="reflect" x1="110" y1="90" x2="420" y2="400" gradientTransform="translate({90 * wave:.1f} 0)"><stop offset="0" stop-color="#00b0ff"/><stop offset="0.5" stop-color="#a870ff"/><stop offset="1" stop-color="#ff5e87"/></linearGradient></defs>
<g transform="translate({8 * side:.2f} {10 * wave:.2f}) rotate({12 + 2 * side:.2f} 256 256)"><path d="{d}" fill="#0d0718" stroke="#0d0718" stroke-width="18" stroke-linejoin="round" opacity="0.75"/><path d="{d}" fill="url(#r)"/><g fill="#0d0718"><ellipse cx="270" cy="204" rx="23" ry="40"/><ellipse cx="348" cy="204" rx="23" ry="40"/></g></g></svg>'''


(HERE.parents[1] / "plugins/phamiliar/ghost").mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as d:
    for i in range(FRAMES):
        f = pathlib.Path(d) / "f.svg"
        f.write_text(frame(i / FRAMES))
        subprocess.run(["rsvg-convert", "-w", str(SIDE), str(f), "-o", str(HERE.parents[1] / f"plugins/phamiliar/ghost/{i:02}.png")], check=True)
