#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Cherie Cherie (Hallandale Beach FL).
Cream field with a gold hairline frame, the two-cherry line mark (same motif as
the on-site SVG) above the wordmark, a letter-spaced kicker, the serif wordmark
(second 'Cherie' in cherry red), a subline, and a checkerboard tile band along
the bottom — the stand floor. Shop identity only — no builder tokens.
Hard fit assertions."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
CREAM = (250, 244, 232)
INK = (38, 25, 27)
INK2 = (74, 58, 59)
CHERRY = (168, 30, 40)
WINE = (86, 29, 38)
GOLD = (192, 150, 67)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                continue
    return ImageFont.load_default()

def SANS(size, bold=True):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNSText.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                continue
    return ImageFont.load_default()

def text_w(d, s, f, tracking=0):
    w = 0
    for ch in s:
        w += d.textlength(ch, font=f) + tracking
    return w - (tracking if s else 0)

def tracked(d, s, f, cx, y, tracking, fill):
    total = 0
    for ch in s:
        total += d.textlength(ch, font=f) + tracking
    total -= tracking
    x = cx - total / 2
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return total

def cherries(d, cx, cy, scale=1.0):
    """Two cherries on crossed stems with a leaf — mirrors the SVG mark."""
    s = scale
    # stems
    d.line([(cx, cy - 26 * s), (cx - 6 * s, cy - 14 * s)], fill=CHERRY, width=max(2, int(3 * s)))
    d.line([(cx - 6 * s, cy - 14 * s), (cx - 13 * s, cy + 2 * s)], fill=CHERRY, width=max(2, int(3 * s)))
    d.line([(cx, cy - 26 * s), (cx + 8 * s, cy - 12 * s)], fill=CHERRY, width=max(2, int(3 * s)))
    d.line([(cx + 8 * s, cy - 12 * s), (cx + 15 * s, cy + 4 * s)], fill=CHERRY, width=max(2, int(3 * s)))
    # leaf
    d.polygon([(cx, cy - 26 * s), (cx + 16 * s, cy - 34 * s), (cx + 20 * s, cy - 26 * s), (cx + 6 * s, cy - 20 * s)],
              fill=(168, 30, 40))
    # cherries (outline circles)
    w = max(3, int(3.4 * s))
    d.ellipse([cx - 13 * s - 9 * s, cy + 2 * s - 9 * s, cx - 13 * s + 9 * s, cy + 2 * s + 9 * s], outline=CHERRY, width=w)
    d.ellipse([cx + 15 * s - 9 * s, cy + 4 * s - 9 * s, cx + 15 * s + 9 * s, cy + 4 * s + 9 * s], outline=CHERRY, width=w)

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # gold hairline frame
    d.rectangle([26, 26, W - 27, H - 27], outline=GOLD, width=2)
    d.rectangle([34, 34, W - 35, H - 35], outline=(222, 205, 160), width=1)

    # cherry mark, centered top
    cherries(d, W // 2, 118, scale=1.5)

    # kicker
    kf = SANS(27)
    tracked(d, "FRENCH-INSPIRED BURGERS", kf, W // 2, 196, 9, CHERRY)

    # wordmark: "Cherie" ink + "Cherie" cherry, one line
    wf = SERIF(108)
    word1, word2 = "Cherie", "Cherie"
    w1 = d.textlength(word1 + " ", font=wf)
    w2 = d.textlength(word2, font=wf)
    total = w1 + w2
    if total > W - 160:
        raise SystemExit(f"wordmark too wide: {total}")
    x = (W - total) / 2
    d.text((x, 240), word1 + " ", font=wf, fill=INK)
    d.text((x + w1, 240), word2, font=wf, fill=CHERRY)

    # subline
    sf = SANS(31, bold=False)
    tracked(d, "Hallandale Beach  ·  Opening early January 2027", sf, W // 2, 392, 1, INK2)

    # menu chip line
    mf = SANS(24, bold=False)
    tracked(d, "Smash  ·  Cherie Burger  ·  Katsu  ·  Cream Soda", mf, W // 2, 448, 2, (122, 100, 96))

    # checkerboard band along the bottom (inside frame)
    sq = 26
    y0 = H - 34 - sq
    x = 34
    i = 0
    while x < W - 34 - 1:
        if i % 2 == 0:
            d.rectangle([x, y0, min(x + sq, W - 35), H - 35], fill=INK)
        x += sq
        i += 1

    # wine accent dots flanking the mark
    d.ellipse([W // 2 - 150, 108, W // 2 - 138, 120], fill=WINE)
    d.ellipse([W // 2 + 138, 108, W // 2 + 150, 120], fill=WINE)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")

if __name__ == "__main__":
    main()