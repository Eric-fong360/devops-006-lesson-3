"""Generate placeholder brand assets (PNG logo + ICO favicon) with Pillow.

Usage: python scripts/make_icons.py  (requires: pip install pillow)
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "static" / "icons"
ICONS.mkdir(parents=True, exist_ok=True)

C1 = (37, 99, 235)   # blue-600
C2 = (79, 70, 229)   # indigo-600


def lerp(a, b, t):
    return int(a + (b - a) * t)


def make_logo(size, supersample=4):
    s = size * supersample
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))

    # Diagonal brand gradient.
    gradient = Image.new("RGBA", (s, s))
    px = gradient.load()
    for y in range(s):
        for x in range(s):
            t = (x + y) / (2 * s - 2)
            px[x, y] = (
                lerp(C1[0], C2[0], t),
                lerp(C1[1], C2[1], t),
                lerp(C1[2], C2[2], t),
                255,
            )

    # Rounded-rectangle mask.
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, s - 1, s - 1), radius=int(s * 0.22), fill=255
    )
    img.paste(gradient, (0, 0), mask)

    # White medical cross.
    draw = ImageDraw.Draw(img)
    bar = s * 0.13
    length = s * 0.50
    c = s / 2
    draw.rectangle((c - bar / 2, c - length / 2, c + bar / 2, c + length / 2), fill="white")
    draw.rectangle((c - length / 2, c - bar / 2, c + length / 2, c + bar / 2), fill="white")

    return img.resize((size, size), Image.LANCZOS)


logo_512 = make_logo(512)
logo_512.save(ICONS / "icon-512.png")
logo_192 = make_logo(192)
logo_192.save(ICONS / "icon-192.png")
logo_192.save(ICONS / "hospital_logo_transparent.png")

favicon = make_logo(64)
favicon.save(ICONS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

print("Generated:", sorted(p.name for p in ICONS.iterdir()))
