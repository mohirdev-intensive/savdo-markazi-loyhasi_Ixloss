"""One-off generator for the INVENTED demo logos and the hero banner.

Dev tool only (needs Pillow, which the site itself does not use). The JPEG
files it writes are committed, so seed_demo and Render never need Pillow.
Run:  python3 -I catalog/demo_art/make_art.py
Colours are the project palette. Nothing here is a real brand or photo.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
BLUE, ORANGE, CREAM, DARK, WHITE = "#1E3A8A", "#F97316", "#FFF1E3", "#1F2937", "#FFFFFF"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CATEGORIES = 8  # same order as seed_demo.CATEGORIES
SCHEMES = [(BLUE, "#3B5BB5", WHITE, ORANGE), (DARK, "#4B5563", WHITE, ORANGE), ("#FDBA8C", CREAM, BLUE, BLUE)]


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    px = ImageDraw.Draw(img)
    a, b = hexrgb(top), hexrgb(bottom)
    for y in range(h):
        t = y / (h - 1)
        px.line([(0, y), (w, y)], fill=tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return img


def glyph(d, cat, cx, cy, r, fill):
    """A simple geometric mark per category (8 different shapes)."""
    k = cat % CATEGORIES
    if k == 0:
        d.polygon([(cx, cy - r), (cx + r, cy + r), (cx - r, cy + r)], fill=fill)
    elif k == 1:
        d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=r // 4, fill=fill)
    elif k == 2:
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=fill)
    elif k == 3:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    elif k == 4:
        d.polygon([(cx - r, cy - r // 2), (cx, cy - r), (cx + r, cy - r // 2), (cx + r, cy + r // 2), (cx, cy + r), (cx - r, cy + r // 2)], fill=fill)
    elif k == 5:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=fill, width=r // 3)
    elif k == 6:
        d.rectangle([cx - r, cy - r // 3, cx + r, cy + r // 3], fill=fill)
        d.rectangle([cx - r // 3, cy - r, cx + r // 3, cy + r], fill=fill)
    else:
        d.polygon([(cx - r, cy + r), (cx - r // 3, cy - r), (cx + r // 3, cy - r), (cx + r, cy + r)], fill=fill)


def store_logo(n):
    S = 2  # draw at 2x, then shrink: smooth edges
    w, h = 800 * S, 600 * S
    cat = n % CATEGORIES
    top, bottom, text, accent = SCHEMES[cat % len(SCHEMES)]
    img = gradient(w, h, top, bottom).convert("RGBA")
    rnd = random.Random(1000 + n)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for _ in range(5):
        r = rnd.randint(70, 190) * S
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        ld.ellipse([x - r, y - r, x + r, y + r], fill=(*hexrgb(accent if rnd.random() < .4 else text), 38))
    img = Image.alpha_composite(img, layer)
    d = ImageDraw.Draw(img)
    cx, cy = w // 2, h // 2 - 40 * S
    d.ellipse([cx - 150 * S, cy - 150 * S, cx + 150 * S, cy + 150 * S], fill=WHITE if text == WHITE else BLUE)
    glyph(d, cat, cx, cy - 55 * S, 38 * S, accent if text == WHITE else ORANGE)
    label = f"{LETTERS[n % 26]}{n // 26 + 1}"
    f = ImageFont.truetype(SERIF, 96 * S)
    d.text((cx, cy + 50 * S), label, font=f, fill=BLUE if text == WHITE else WHITE, anchor="mm")
    d.rounded_rectangle([cx - 90 * S, h - 120 * S, cx + 90 * S, h - 108 * S], radius=6 * S, fill=accent)
    return img.convert("RGB").resize((800, 600), Image.LANCZOS)


def hero_banner():
    S = 1
    w, h = 1600, 700
    img = gradient(w, h, "#9DB5EA", "#3A5DB5").convert("RGBA")
    d = ImageDraw.Draw(img)
    # warm sun glow
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i, a in enumerate(range(10, 70, 6)):
        r = 330 - i * 28
        gd.ellipse([1250 - r, 170 - r, 1250 + r, 170 + r], fill=(249, 115, 22, a))
    img = Image.alpha_composite(img, glow)
    d = ImageDraw.Draw(img)
    # glass atrium: tall arched windows with warm light
    for i in range(7):
        x0 = 120 + i * 210
        d.rounded_rectangle([x0, 150, x0 + 170, h + 40], radius=85, fill=(30, 58, 138, 235))
        d.rounded_rectangle([x0 + 12, 162, x0 + 158, h + 40], radius=75, fill=hexrgb("#27479A"))
        for j in range(4):
            d.line([(x0 + 12, 330 + j * 90), (x0 + 158, 330 + j * 90)], fill=hexrgb("#5C7BD0"), width=3)
        d.line([(x0 + 85, 162), (x0 + 85, h)], fill=hexrgb("#5C7BD0"), width=3)
    # lit floor strip with reflection
    d.rectangle([0, h - 90, w, h], fill=hexrgb("#FFE2C7"))
    for x in range(0, w, 160):
        d.line([(x, h - 90), (x - 60, h)], fill=hexrgb("#F6C79E"), width=3)
    # floating shop-sign lights
    rnd = random.Random(7)
    for _ in range(26):
        x, y, r = rnd.randint(40, w - 40), rnd.randint(60, 140), rnd.randint(4, 9)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 241, 227, 230))
    return img.convert("RGB")


if __name__ == "__main__":
    for n in range(30):
        store_logo(n).save(HERE / f"store-{n + 1:02d}.jpg", quality=82, optimize=True)
    hero_banner().save(HERE.parent.parent / "static" / "img" / "hero.jpg", quality=80, optimize=True, progressive=True)
    print("done")
