#!/usr/bin/env python3
"""Draw the front page of 4 December 2026 in one 1024x1024 PNG.

Deterministic: no network, no randomness, no timestamps. Pure Pillow.
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (179, 39, 30)
BLUE = (31, 78, 121)
GOLD = (201, 162, 39)
GREY = (90, 86, 78)
SKY = (168, 205, 225)
LIGHT = (233, 228, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, y, x0=36, x1=988, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=font(SANS_B, 19), fill=color)
    return y + 26


def headline(draw, x, y, text, fnt, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def venezuela_scene(draw, x0, y0, x1, y1):
    """Flat scene: sky, sun, runway, plane, Venezuelan tricolour, crowd."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    draw.ellipse([x1 - 78, y0 + 18, x1 - 18, y0 + 78], fill=(245, 214, 110))
    # clouds
    for cx, cy in ((x0 + 40, y0 + 34), (x0 + 150, y0 + 22), (x0 + 250, y0 + 40)):
        draw.ellipse([cx, cy, cx + 74, cy + 26], fill=(240, 244, 246))
    # flag stripes on a pole at left
    fx, fy = x0 + 18, y0 + 118
    draw.rectangle([fx, fy, fx + 6, y1 - 40], fill=INK)
    draw.rectangle([fx + 6, fy, fx + 96, fy + 16], fill=(252, 209, 22))
    draw.rectangle([fx + 6, fy + 16, fx + 96, fy + 32], fill=(0, 47, 108))
    draw.rectangle([fx + 6, fy + 32, fx + 96, fy + 48], fill=(206, 17, 38))
    # runway
    draw.rectangle([x0, y1 - 64, x1, y1], fill=(88, 88, 88))
    for i in range(5):
        dx = x0 + 20 + i * 68
        draw.rectangle([dx, y1 - 34, dx + 34, y1 - 28], fill=(247, 243, 232))
    # plane silhouette
    px, py = x0 + 150, y0 + 150
    draw.ellipse([px, py, px + 190, py + 34], fill=(30, 30, 30))
    draw.polygon([(px + 150, py + 6), (px + 205, py - 26), (px + 214, py - 8),
                  (px + 176, py + 14)], fill=(30, 30, 30))
    draw.polygon([(px + 60, py + 28), (px + 96, py + 58), (px + 118, py + 30)],
                 fill=(30, 30, 30))
    draw.polygon([(px + 176, py + 10), (px + 196, py + 34), (px + 176, py + 34)],
                 fill=(30, 30, 30))
    for wx in range(px + 22, px + 130, 22):
        draw.rectangle([wx, py + 8, wx + 12, py + 16], fill=SKY)
    # crowd dots
    for i, cx in enumerate(range(x0 + 30, x1 - 20, 26)):
        cy = y1 - 78 + (i % 2) * 8
        draw.ellipse([cx, cy, cx + 12, cy + 12], fill=RED if i % 3 else BLUE)


def chip_scene(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(24, 40, 56))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    s = 56
    bw, bh = x1 - x0, y1 - y0
    for i in range(4):
        px = x0 + 18 + i * ((bw - 36) // 3)
        draw.line([(px, y0 + 8), (px, cy - s // 2)], fill=GOLD, width=4)
        draw.line([(px, cy + s // 2), (px, y1 - 8)], fill=GOLD, width=4)
        py = y0 + 14 + i * ((bh - 28) // 3)
        draw.line([(x0 + 8, py), (cx - s // 2, py)], fill=GOLD, width=4)
        draw.line([(cx + s // 2, py), (x1 - 8, py)], fill=GOLD, width=4)
    draw.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
                   fill=(18, 110, 76))
    draw.rectangle([cx - s // 2 + 9, cy - s // 2 + 9, cx + s // 2 - 9,
                    cy + s // 2 - 9], outline=GOLD, width=3)
    draw.text((cx - 16, cy - 12), "AI", font=font(SANS_B, 22), fill=(255, 255, 255))


def pipeline_scene(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(222, 214, 196))
    draw.rectangle([x0, (y0 + y1) // 2 - 16, x1, (y0 + y1) // 2 + 16],
                   fill=(120, 120, 120))
    for bx in range(x0 + 40, x1 - 20, 90):
        draw.rectangle([bx, (y0 + y1) // 2 - 26, bx + 14,
                        (y0 + y1) // 2 + 26], fill=(90, 90, 90))
    # document + pen
    dx, dy = x1 - 118, y0 + 12
    draw.rectangle([dx, dy, dx + 88, dy + 76], fill=(255, 255, 255),
                   outline=INK, width=2)
    for i, ln in enumerate((52, 38, 46, 32)):
        draw.line([(dx + 12, dy + 16 + i * 14), (dx + 12 + ln, dy + 16 + i * 14)],
                  fill=GREY, width=3)
    draw.line([(dx + 76, dy + 70), (dx + 98, dy + 90)], fill=RED, width=6)
    draw.polygon([(dx + 93, dy + 84), (dx + 106, dy + 96),
                  (dx + 98, dy + 101), (dx + 90, dy + 94)], fill=RED)


def gaza_scene(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(196, 222, 214))
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(120, 150, 110))
    # helmets in a row
    for i in range(4):
        cx = x0 + 34 + i * 52
        draw.arc([cx, y0 + 22, cx + 40, y0 + 62], 180, 360, fill=BLUE, width=6)
        draw.line([(cx, y0 + 42), (cx + 40, y0 + 42)], fill=BLUE, width=6)
        draw.rectangle([cx + 16, y0 + 62, cx + 24, y0 + 78], fill=BLUE)


def kyiv_scene(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(30, 34, 44))
    # embassy building + flag
    draw.rectangle([x0 + 40, y0 + 52, x0 + 150, y1 - 14], fill=(210, 200, 170))
    for wx in (x0 + 56, x0 + 88, x0 + 120):
        draw.rectangle([wx, y0 + 64, wx + 18, y0 + 80], fill=(60, 60, 60))
    draw.rectangle([x0 + 92, y0 + 22, x0 + 96, y0 + 52], fill=INK)
    draw.rectangle([x0 + 96, y0 + 22, x0 + 136, y0 + 34], fill=(0, 0, 0))
    draw.rectangle([x0 + 96, y0 + 34, x0 + 136, y0 + 46], fill=(221, 0, 0))
    draw.rectangle([x0 + 96, y0 + 46, x0 + 136, y0 + 58], fill=(255, 206, 0))
    # drone + sparks
    draw.ellipse([x1 - 62, y0 + 20, x1 - 22, y0 + 44], fill=(200, 200, 200))
    draw.line([(x1 - 70, y0 + 14), (x1 - 14, y0 + 14)], fill=(200, 200, 200), width=3)
    draw.line([(x1 - 70, y0 + 50), (x1 - 14, y0 + 50)], fill=(200, 200, 200), width=3)
    for sx, sy in ((x1 - 84, y0 + 66), (x1 - 96, y0 + 82), (x1 - 70, y0 + 92)):
        draw.line([(sx - 8, sy), (sx + 8, sy)], fill=(255, 170, 40), width=4)
        draw.line([(sx, sy - 8), (sx, sy + 8)], fill=(255, 170, 40), width=4)


def markets_scene(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(232, 222, 208))
    # falling chart
    pts = [(x0 + 16, y0 + 26), (x0 + 56, y0 + 38), (x0 + 96, y0 + 34),
           (x0 + 136, y0 + 58), (x0 + 176, y0 + 76)]
    draw.line(pts, fill=RED, width=5)
    draw.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 16, pts[-1][1] - 2),
                  (pts[-1][0] - 4, pts[-1][1] + 14)], fill=RED)
    draw.text((x0 + 14, y1 - 34), "Brent $92.94", font=font(SANS_B, 20), fill=INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.text((W // 2, 30), "THE WORLD TODAY",
           font=font(SERIF_B, 62), fill=INK, anchor="ma")
    rule(d, 108, width=3)
    d.text((W // 2, 118), "FRIDAY  ·  4 DECEMBER 2026",
           font=font(SANS_B, 22), fill=RED, anchor="ma")
    d.text((W // 2, 146), "THE DAY'S WORLD NEWS IN ONE PAGE",
           font=font(SANS, 17), fill=GREY, anchor="ma")
    rule(d, 176, width=2)

    # ---- Lead: Venezuela ----
    y = 192
    y = kicker(d, 36, y, "VENEZUELA  ·  LEAD")
    y = headline(d, 36, y, "González comes home after two years in exile",
                 font(SERIF_B, 40), 560, 48)
    y += 6
    y = para(d, (36, y),
             "Edmundo González lands in Caracas to crowds chanting "
             "\u201celections now\u201d, greeted by Nobel laureate María Corina "
             "Machado — weeks after Nicolás Maduro was removed from power.",
             font(SANS, 21), 560, 28)
    venezuela_scene(d, 624, 192, 988, 452)
    d.text((624, 458), "González returns to Caracas.  Photo: drawn.",
           font=font(SANS, 14), fill=GREY)

    rule(d, 492, width=2)

    # ---- Middle row: two stories, scene left + text right ----
    # Story 2: Nvidia / Senate
    y = 508
    y = kicker(d, 36, y, "UNITED STATES  ·  TECHNOLOGY")
    chip_scene(d, 36, y + 4, 166, y + 114)
    y = headline(d, 182, y, "Senate grills Nvidia chief over chips reaching China",
                 font(SERIF_B, 24), 318, 29)
    y = para(d, (182, y + 4),
             "Huang admits chip smuggling and a hidden clearance.",
             font(SANS, 17), 318, 22)
    # Story 3: Trump
    y = 508
    y = kicker(d, 524, y, "UNITED STATES  ·  POLITICS")
    pipeline_scene(d, 524, y + 4, 654, y + 114)
    y = headline(d, 670, y, "Trump signs permitting overhaul, touts Keystone XL",
                 font(SERIF_B, 24), 318, 29)
    y = para(d, (670, y + 4),
             "Bipartisan bill signed Thursday, plus 63 pardons.",
             font(SANS, 17), 318, 22)

    rule(d, 680, width=2)

    # ---- Bottom row: three stories ----
    cols = [(36, 292), (372, 292), (708, 280)]
    stories = [
        ("MIDDLE EAST  ·  GAZA", "500-strong force for Gaza in two months",
         "An international stabilization force is outlined, with the first "
         "troops due in about sixty days.", gaza_scene),
        ("EUROPE  ·  UKRAINE", "Berlin summons envoy over embassy strike",
         "Germany pledges more IRIS-T missiles after the strike damaged "
         "its embassy.", kyiv_scene),
        ("MARKETS", "Oil slides, Bitcoin in sharpest fall in years",
         "Brent falls to $92.94, WTI to $84.36; Bitcoin in its sharpest "
         "daily fall in four years.", markets_scene),
    ]
    for (cx, cw), (kick, head, summ, scene) in zip(cols, stories):
        y = 696
        y = kicker(d, cx, y, kick)
        scene(d, cx, y + 2, cx + cw, y + 98)
        y += 106
        y = headline(d, cx, y, head, font(SERIF_B, 22), cw, 26)
        y = para(d, (cx, y + 4), summ, font(SANS, 16), cw, 20)

    # ---- Footer ticker ----
    d.rectangle([0, 962, W, H], fill=INK)
    d.text((W // 2, 978),
           "ALSO:  EU cuts asylum pledges  ·  Serbia to boycott vote  ·  "
           "Gaia maps the Milky Way  ·  DoorDash AI data breach",
           font=font(SANS_B, 14), fill=(247, 243, 232), anchor="ma")

    out = os.path.join(ROOT_DIR, "entry.png")
    img.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    build()
