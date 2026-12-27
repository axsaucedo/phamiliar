"""The ghost and its bubble as pictures, for the spikes that send them to the terminal. Needs Pillow, which this Mac has."""
import functools, io, pathlib
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
FRAMES = 24
FONT = "/System/Library/Fonts/SFNSRounded.ttf"
if not pathlib.Path(FONT).exists():
    FONT = "/System/Library/Fonts/SFNS.ttf"


def png(im):
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


@functools.cache
def ghost(n, side):
    return Image.open(HERE.parents[1] / f"plugins/phamiliar/ghost/{n:02}.png").convert("RGBA").resize((side, side), Image.LANCZOS)


def wrapped(text, font, wide):
    lines = []
    for part in text.splitlines() or [""]:
        line = ""
        for word in part.split():
            while font.getlength(word) > wide:  # a path or a hash with no blank in it
                n = max(1, next(i for i in range(1, len(word) + 1) if font.getlength(word[:i]) > wide) - 1)
                lines += [line] if line else []
                lines.append(word[:n])
                line, word = "", word[n:]
            if line and font.getlength(line + " " + word) > wide:
                lines.append(line)
                line = word
            else:
                line = (line + " " + word).strip()
        lines.append(line)
    return lines[:7] + ["..."] if len(lines) > 8 else lines


def bubble(text, size=26, wide=420, tail="right"):
    """A bubble as large as its words, with its tail at the foot, on the side where the ghost is."""
    font = ImageFont.truetype(FONT, size)
    lines, step, pad, foot = wrapped(text, font, wide), round(size * 1.3), round(size * 0.8), round(size * 0.8)
    w = round(max([font.getlength(x) for x in lines] + [size * 2])) + 2 * pad
    h = step * len(lines) + 2 * pad - round(size * 0.3)
    k = 3  # drawn three times as large, for soft edges
    mask = Image.new("L", (w * k, (h + foot) * k), 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, w * k - 1, h * k - 1), radius=pad * k, fill=255)
    x = w - pad * 2 if tail == "right" else pad * 2
    lean = foot if tail == "right" else -foot
    d.polygon([((x - foot * 0.7) * k, (h - 2) * k), ((x + foot * 0.7) * k, (h - 2) * k), ((x + lean) * k, (h + foot) * k - 1)], fill=255)
    from PIL import ImageFilter
    inner = mask.filter(ImageFilter.MinFilter(4 * k + 1)).resize((w, h + foot), Image.LANCZOS)
    mask = mask.resize((w, h + foot), Image.LANCZOS)
    # The line runs from blue to pink, as the ghost does.
    a, m, b = (0, 176, 255), (168, 112, 255), (255, 94, 135)
    ramp = Image.new("RGB", (w, 1))
    for i in range(w):
        t = 2 * i / max(1, w - 1)
        p, q, t = (a, m, t) if t < 1 else (m, b, t - 1)
        ramp.putpixel((i, 0), tuple(round(u + (v - u) * t) for u, v in zip(p, q)))
    out = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    out.paste(ramp.resize(mask.size), (0, 0), mask)
    out.paste(Image.new("RGB", mask.size, (24, 13, 44)), (0, 0), inner)
    t = ImageDraw.Draw(out)
    for i, line in enumerate(lines):
        t.text((pad, pad - round(size * 0.2) + i * step), line, font=font, fill=(241, 234, 255, 255))
    return out
