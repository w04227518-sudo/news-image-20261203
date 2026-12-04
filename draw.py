#!/usr/bin/env python3
"""Draw Thursday 3 December 2026 world news as one 1024x1024 front page.

Every scene is drawn from scratch with PIL (no photos, no network).
All 31 stories were verified against dated sources as 3 December 2026 news;
see verification.md. Deterministic: same bytes on every run.
"""

from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1024, 1024
NAVY = (13, 28, 56)
NAVY2 = (24, 44, 82)
NAVY3 = (36, 60, 104)
GOLD = (214, 178, 60)
RED = (176, 32, 32)
RED_LT = (226, 74, 74)
PAPER = (250, 247, 240)
CARD = (255, 255, 255)
INK = (22, 22, 22)
GREY = (96, 96, 96)
LINE = (205, 199, 186)
TEAL = (14, 110, 110)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, width, text, fnt, fill, leading=None, max_lines=None):
    """Draw wrapped text; return y just below the last line."""
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def pill(draw, x, y, label, fnt, fg, bg):
    w = int(draw.textlength(label, font=fnt)) + 12
    h = fnt.size + 8
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    draw.text((x + 6, y + 4), label, font=fnt, fill=fg)
    return w


def badge(draw, cx, cy, num, r=13):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    fnt = font(SANS_B, 15)
    tw = draw.textlength(str(num), font=fnt)
    draw.text((cx - tw / 2, cy - 8), str(num), font=fnt, fill=(255, 255, 255))


def scene_box(draw, x, y, w, h, sky):
    draw.rectangle([x, y, x + w, y + h], fill=sky)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 96], fill=NAVY)
d.text((16, 10), "THE WORLD IN ONE DAY", font=font(SANS_B, 13), fill=GOLD)
right = "31 STORIES  ·  13 REGIONS  ·  EVERY STORY SOURCED"
d.text((W - 16 - d.textlength(right, font=font(SANS_B, 12)), 11), right,
       font=font(SANS_B, 12), fill=(200, 205, 220))
d.text((14, 26), "Thursday 3 December 2026", font=font(SERIF, 52), fill=(255, 255, 255))
sub = "Kyiv counts 25 dead  ·  Kim heads home  ·  Clipper flies by Earth tonight"
d.text((16, 80), sub, font=font(SANS, 14), fill=(190, 198, 214))
d.rectangle([0, 94, W, 96], fill=RED)

# ------------------------------------------------------------- numbers bar
nums = [
    ("25", "killed across Ukraine"),
    ("224", "feared dead off Mauritania"),
    ("181,000", "US jobless claims, record low"),
    ("20:14 UTC", "Clipper closest approach"),
    ("3,915", "Nepal missing declared dead"),
    ("38°C", "Sydney tops 38°C"),
]
d.rectangle([0, 96, W, 142], fill=NAVY2)
d.text((12, 106), "THURSDAY", font=font(SANS_B, 12), fill=GOLD)
d.text((12, 122), "IN NUMBERS", font=font(SANS_B, 12), fill=GOLD)
cell_w = (W - 120) // 6
for i, (big, small) in enumerate(nums):
    x = 120 + i * cell_w
    if i:
        d.line([x - 6, 102, x - 6, 136], fill=NAVY3, width=1)
    d.text((x, 100), big, font=font(SANS_B, 19), fill=(255, 255, 255))
    d.text((x, 123), small, font=font(SANS, 8), fill=(185, 192, 208))

# ---------------------------------------------------------------- timeline
d.rectangle([0, 142, W, 168], fill=(255, 255, 255))
d.text((12, 150), "THE DAY IN UTC", font=font(SANS_B, 11), fill=RED)
tl = [
    ("00:19", "Kim heads home"),
    ("04:30", "Mackay quake"),
    ("11:34", "Kyiv toll reported"),
    ("13:30", "US jobless claims"),
    ("15:00", "Huang testifies"),
    ("20:14", "Clipper flyby"),
    ("21:55", "Supreme Court rules"),
]
tx = 128
d.line([128, 156, W - 14, 156], fill=LINE, width=1)
seg = (W - 14 - 128) / len(tl)
for i, (t, label) in enumerate(tl):
    lx = 128 + i * seg
    d.ellipse([lx - 3, 153, lx + 3, 159], fill=RED)
    d.text((lx, 143), t, font=font(SANS_B, 9), fill=INK)
    d.text((lx, 160), label, font=font(SANS, 8), fill=GREY)
d.line([0, 168, W, 168], fill=LINE, width=1)

# ------------------------------------------------------------------- scenes
# Each scene draws a flat, hand-drawn-style illustration inside (x, y, w, h).

def sc_mall(d, x, y, w, h):
    scene_box(d, x, y, w, h, (44, 52, 74))  # dusk
    d.ellipse([x + w - 34, y + 10, x + w - 14, y + 30], fill=(232, 190, 90))
    for bx, bw, bh in [(0, 34, 62), (40, 26, 84), (72, 30, 56), (108, 26, 74)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(24, 28, 44))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            for wx in range(x + bx + 5, x + bx + bw - 6, 10):
                d.rectangle([wx, wy, wx + 4, wy + 6], fill=(240, 200, 90))
    d.rectangle([x + w - 118, y + h - 52, x + w - 8, y + h], fill=(150, 148, 140))
    d.rectangle([x + w - 118, y + h - 58, x + w - 8, y + h - 52], fill=(120, 40, 40))
    d.polygon([(x + w - 96, y + h - 62), (x + w - 88, y + h - 84), (x + w - 80, y + h - 62)],
              fill=(240, 140, 40))
    d.polygon([(x + w - 76, y + h - 58), (x + w - 66, y + h - 92), (x + w - 56, y + h - 58)],
              fill=(250, 90, 30))


def sc_train(d, x, y, w, h):
    scene_box(d, x, y, w, h, (150, 190, 215))  # pale sky
    d.polygon([(x, y + h), (x + w * 0.25, y + h * 0.25), (x + w * 0.55, y + h * 0.3),
               (x + w * 0.8, y + h * 0.55), (x + w, y + h)], fill=(110, 150, 105))
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.7, y + h * 0.35), (x + w, y + h * 0.6),
               (x + w, y + h)], fill=(90, 130, 95))
    ty = y + h * 0.52
    d.rectangle([x + 8, ty, x + w - 8, ty + 34], fill=(38, 90, 52))
    d.rectangle([x + 8, ty, x + w - 8, ty + 8], fill=(200, 170, 60))
    for i in range(6):
        wx = x + 22 + i * ((w - 44) // 6)
        d.rectangle([wx, ty + 13, wx + 26, ty + 26], fill=(255, 240, 180))
    d.rectangle([x + w - 46, ty + 34, x + w - 30, ty + 44], fill=(30, 30, 30))
    d.rectangle([x + 24, ty + 34, x + 40, ty + 44], fill=(30, 30, 30))
    d.line([x, ty + 44, x + w, ty + 44], fill=(70, 70, 70), width=3)
    d.rectangle([x + w - 30, y + 8, x + w - 8, y + 26], fill=(220, 60, 60))
    d.ellipse([x + w - 24, y + 13, x + w - 14, y + 21], fill=(255, 255, 255))


def sc_clipper(d, x, y, w, h):
    scene_box(d, x, y, w, h, (8, 12, 34))  # deep space
    for sx, sy in [(18, 20), (60, 44), (110, 16), (170, 30), (230, 52), (280, 18), (40, 70), (200, 66)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    d.ellipse([x - w * 0.35, y + h * 0.55, x + w * 0.75, y + h * 1.9], fill=(52, 110, 180))
    d.ellipse([x - w * 0.35, y + h * 0.55, x + w * 0.75, y + h * 1.9], outline=(140, 190, 235), width=2)
    d.arc([x - w * 0.35, y + h * 0.55, x + w * 0.75, y + h * 1.9], 200, 330, fill=(190, 225, 250), width=3)
    cx, cy = x + w * 0.62, y + h * 0.32
    d.rectangle([cx - 52, cy - 7, cx - 12, cy + 7], fill=(40, 90, 160))
    d.rectangle([cx + 12, cy - 7, cx + 52, cy + 7], fill=(40, 90, 160))
    d.rectangle([cx - 12, cy - 5, cx + 12, cy + 5], fill=(220, 220, 225))
    d.polygon([(cx + 12, cy - 5), (cx + 26, cy), (cx + 12, cy + 5)], fill=(240, 200, 90))
    d.line([cx - 52, cy, cx - 66, cy - 14], fill=(200, 200, 200), width=2)


def sc_tower(d, x, y, w, h):
    scene_box(d, x, y, w, h, (216, 178, 130))  # desert dusk
    d.ellipse([x + w - 40, y + 12, x + w - 16, y + 36], fill=(245, 220, 160))
    for bx, bw, bh in [(0, 30, 46), (36, 24, 66), (120, 28, 56), (152, 24, 40)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(90, 70, 58))
    tx = x + w * 0.42
    d.rectangle([tx, y + 18, tx + 26, y + h], fill=(60, 66, 84))
    d.rectangle([tx - 4, y + 12, tx + 30, y + 18], fill=(60, 66, 84))
    for wy in range(y + 24, y + h - 8, 14):
        d.rectangle([tx + 6, wy, tx + 20, wy + 7], fill=(250, 210, 120))
    d.line([x + w * 0.7, y + 6, tx + 13, y + 26], fill=(200, 60, 40), width=3)
    d.ellipse([tx + 8, y + 30, tx + 18, y + 40], fill=(250, 120, 40))
    d.polygon([(tx + 4, y + 44), (tx + 12, y + 62), (tx + 22, y + 44)], fill=(240, 90, 30))


def sc_capitol(d, x, y, w, h):
    scene_box(d, x, y, w, h, (168, 200, 226))  # capitol sky
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 130, 80))
    bx = x + w * 0.2
    d.rectangle([bx, y + h - 62, bx + w * 0.6, y + h - 14], fill=(240, 238, 230))
    d.ellipse([bx + w * 0.24, y + h - 96, bx + w * 0.36, y + h - 56], fill=(240, 238, 230))
    d.rectangle([bx + w * 0.27, y + h - 104, bx + w * 0.33, y + h - 92], fill=(220, 220, 215))
    for i in range(5):
        cx = bx + 12 + i * ((w * 0.6 - 24) // 5)
        d.rectangle([cx, y + h - 58, cx + 7, y + h - 16], fill=(200, 198, 190))
    d.rectangle([x + w - 58, y + 12, x + w - 14, y + 40], fill=(24, 44, 82))
    d.rectangle([x + w - 52, y + 17, x + w - 20, y + 35], fill=(60, 180, 90))
    d.text((x + w - 50, y + 19), "AI", font=font(SANS_B, 11), fill=(255, 255, 255))


def sc_parliament(d, x, y, w, h):
    scene_box(d, x, y, w, h, (240, 200, 150))  # warm Delhi sky
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 140, 90))
    bx = x + w * 0.16
    d.rectangle([bx, y + h - 58, bx + w * 0.68, y + h - 12], fill=(214, 170, 120))
    d.ellipse([bx + w * 0.26, y + h - 88, bx + w * 0.42, y + h - 54], fill=(200, 150, 100))
    for i in range(6):
        cx = bx + 8 + i * ((w * 0.68 - 16) // 6)
        d.rectangle([cx, y + h - 54, cx + 6, y + h - 14], fill=(180, 130, 85))
    d.rectangle([x + 10, y + 10, x + 34, y + 34], fill=(255, 153, 51))
    d.rectangle([x + 10, y + 18, x + 34, y + 26], fill=(255, 255, 255))
    d.rectangle([x + 10, y + 26, x + 34, y + 34], fill=(19, 136, 8))
    d.ellipse([x + 18, y + 20, x + 26, y + 28], fill=(0, 0, 128))


def sc_nepal(d, x, y, w, h):
    scene_box(d, x, y, w, h, (170, 205, 230))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.2), (x + w * 0.6, y + h)], fill=(120, 140, 170))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.75, y + h * 0.3), (x + w, y + h)], fill=(95, 118, 150))
    d.polygon([(x + w * 0.24, y + h * 0.2), (x + w * 0.3, y + h * 0.32), (x + w * 0.36, y + h * 0.2)],
              fill=(255, 255, 255))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 130, 170))
    d.polygon([(x + w * 0.1, y + h - 26), (x + w * 0.5, y + h - 44), (x + w * 0.9, y + h - 26)],
              fill=(140, 180, 210))
    d.rectangle([x + w * 0.6, y + h - 46, x + w * 0.72, y + h - 26], fill=(150, 90, 60))
    d.polygon([(x + w * 0.58, y + h - 46), (x + w * 0.66, y + h - 58), (x + w * 0.74, y + h - 46)],
              fill=(110, 60, 40))


def sc_quake(d, x, y, w, h):
    scene_box(d, x, y, w, h, (150, 190, 220))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(60, 120, 150))
    d.arc([x - 10, y + h - 34, x + w * 0.5, y + h + 6], 180, 360, fill=(240, 248, 255), width=4)
    d.arc([x + w * 0.3, y + h - 30, x + w + 10, y + h + 10], 180, 360, fill=(240, 248, 255), width=4)
    for bx, bw, bh, tilt in [(8, 26, 44, -4), (44, 22, 58, 3), (76, 28, 38, -3), (112, 24, 50, 4)]:
        d.rectangle([x + bx, y + h - 22 - bh, x + bx + bw, y + h - 22], fill=(120, 110, 100))
        d.line([x + bx + bw // 2, y + h - 22 - bh, x + bx + bw // 2 + tilt, y + h - 22 - bh - 12],
               fill=(70, 70, 70), width=2)
    d.polygon([(x + 10, y + 16), (x + 30, y + 8), (x + 42, y + 20), (x + 58, y + 10),
               (x + 78, y + 22), (x + 96, y + 12), (x + 118, y + 20), (x + 140, y + 10),
               (x + 160, y + 18), (x + 182, y + 12)], fill=None, outline=(176, 32, 32), width=3)
    d.ellipse([x + w - 24, y + 10, x + w - 8, y + 26], fill=(245, 220, 120))


def sc_haiti(d, x, y, w, h):
    scene_box(d, x, y, w, h, (170, 205, 225))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.35), (x + w * 0.65, y + h * 0.5),
               (x + w, y + h * 0.4), (x + w, y + h)], fill=(110, 150, 105))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(70, 110, 140))
    d.rectangle([x + w * 0.14, y + h - 52, x + w * 0.42, y + h - 26], fill=(60, 90, 60))
    d.rectangle([x + w * 0.18, y + h - 48, x + w * 0.24, y + h - 40], fill=(200, 220, 235))
    d.rectangle([x + w * 0.3, y + h - 48, x + w * 0.36, y + h - 40], fill=(200, 220, 235))
    d.rectangle([x + w * 0.55, y + h - 44, x + w * 0.86, y + h - 26], fill=(140, 140, 130))
    for i in range(3):
        cx = x + w * 0.6 + i * 18
        d.ellipse([cx, y + h - 24, cx + 12, y + h - 12], fill=(25, 25, 25))
    d.rectangle([x + 8, y + 8, x + 32, y + 26], fill=(0, 32, 96))
    d.rectangle([x + 8, y + 14, x + 32, y + 20], fill=(255, 255, 255))
    d.rectangle([x + 8, y + 20, x + 32, y + 26], fill=(210, 16, 52))

def sc_court(d, x, y, w, h):
    scene_box(d, x, y, w, h, (200, 210, 225))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(110, 120, 110))
    bx = x + w * 0.18
    d.rectangle([bx, y + h - 56, bx + w * 0.64, y + h - 12], fill=(225, 222, 212))
    d.polygon([(bx - 6, y + h - 56), (bx + w * 0.32, y + h - 82), (bx + w * 0.64 + 6, y + h - 56)],
              fill=(200, 196, 186))
    for i in range(4):
        cx = bx + 10 + i * ((w * 0.64 - 20) // 4)
        d.rectangle([cx, y + h - 54, cx + 6, y + h - 14], fill=(190, 186, 176))
    d.rectangle([x + w - 52, y + 34, x + w - 16, y + 44], fill=(120, 80, 40))
    d.rectangle([x + w - 40, y + 20, x + w - 28, y + 36], fill=(120, 80, 40))
    d.rectangle([x + w - 52, y + 44, x + w - 16, y + 48], fill=(90, 60, 30))


def sc_jets(d, x, y, w, h):
    scene_box(d, x, y, w, h, (140, 180, 220))
    d.ellipse([x + w - 36, y + 10, x + w - 12, y + 34], fill=(250, 230, 170))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(40, 90, 130))
    d.arc([x + 6, y + h - 36, x + w * 0.4, y + h - 6], 180, 360, fill=(220, 240, 250), width=3)
    d.arc([x + w * 0.55, y + h - 32, x + w - 6, y + h - 4], 180, 360, fill=(220, 240, 250), width=3)
    jx, jy = x + w * 0.3, y + h * 0.3
    d.polygon([(jx, jy), (jx + 34, jy + 6), (jx, jy + 12)], fill=(70, 80, 95))
    d.polygon([(jx + 8, jy + 2), (jx + 16, jy - 8), (jx + 20, jy + 4)], fill=(70, 80, 95))
    jx2, jy2 = x + w * 0.55, y + h * 0.55
    d.polygon([(jx2, jy2), (jx2 + 40, jy2 + 5), (jx2, jy2 + 10)], fill=(50, 55, 65))
    d.polygon([(jx2 + 10, jy2 + 1), (jx2 + 20, jy2 - 10), (jx2 + 24, jy2 + 3)], fill=(50, 55, 65))
    d.polygon([(jx2 + 40, jy2 + 2), (jx2 + 52, jy2 + 5), (jx2 + 40, jy2 + 8)], fill=(200, 60, 40))
    d.line([jx - 20, jy + 6, jx - 4, jy + 6], fill=(255, 255, 255), width=2)


def sc_ships(d, x, y, w, h):
    scene_box(d, x, y, w, h, (175, 205, 225))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(50, 100, 140))
    d.arc([x + 4, y + h - 40, x + w * 0.4, y + h - 12], 180, 360, fill=(220, 240, 250), width=3)
    d.arc([x + w * 0.5, y + h - 38, x + w - 4, y + h - 10], 180, 360, fill=(220, 240, 250), width=3)
    for sx, hull, deck in [(8, (40, 50, 60), (200, 60, 50)), (w * 0.42, (50, 60, 70), (60, 120, 200)),
                           (w * 0.72, (40, 50, 60), (240, 180, 60))]:
        d.polygon([(x + sx, y + h - 42), (x + sx + 56, y + h - 42),
                   (x + sx + 50, y + h - 26), (x + sx + 6, y + h - 26)], fill=hull)
        for i, col in enumerate([deck, (240, 240, 240), deck]):
            d.rectangle([x + sx + 8 + i * 14, y + h - 56, x + sx + 20 + i * 14, y + h - 42],
                        fill=col)
    d.rectangle([x + w - 40, y + 8, x + w - 8, y + 30], fill=(255, 255, 255))
    d.rectangle([x + w - 40, y + 8, x + w - 8, y + 15], fill=(200, 40, 40))
    d.text((x + w - 37, y + 16), "SEIZED", font=font(SANS_B, 7), fill=(176, 32, 32))


def sc_market(d, x, y, w, h):
    scene_box(d, x, y, w, h, (18, 22, 48))  # dark terminal
    bars = [0.55, 0.72, 0.62, 0.8, 0.5, 0.38, 0.3]
    bw = (w - 30) // len(bars)
    for i, frac in enumerate(bars):
        bx = x + 12 + i * bw
        bh = int(h * 0.62 * frac)
        col = (220, 60, 50) if i >= 4 else (90, 160, 110)
        d.rectangle([bx, y + h - 16 - bh, bx + bw - 5, y + h - 16], fill=col)
    d.line([x + 10, y + 14, x + w * 0.45, y + h * 0.45, x + w - 12, y + h - 20],
           fill=(240, 90, 70), width=3)
    d.polygon([(x + w - 26, y + h - 20), (x + w - 12, y + h - 20), (x + w - 12, y + h - 8)],
              fill=(240, 90, 70))
    d.ellipse([x + 12, y + 10, x + 52, y + 30], fill=(90, 160, 220))
    d.ellipse([x + 34, y + 8, x + 66, y + 28], fill=(120, 190, 240))
    d.ellipse([x + 24, y + 18, x + 56, y + 38], fill=(70, 140, 200))


def sc_elnino(d, x, y, w, h):
    scene_box(d, x, y, w, h, (16, 24, 52))  # night ocean
    d.ellipse([x + w * 0.22, y + h * 0.18, x + w * 0.78, y + h * 0.95], fill=(40, 90, 160))
    d.ellipse([x + w * 0.3, y + h * 0.28, x + w * 0.7, y + h * 0.6], fill=(220, 110, 50))
    d.ellipse([x + w * 0.36, y + h * 0.34, x + w * 0.64, y + h * 0.54], fill=(240, 170, 60))
    d.arc([x + w * 0.22, y + h * 0.18, x + w * 0.78, y + h * 0.95], 200, 340,
          fill=(140, 190, 235), width=2)
    # thermometer, right
    tx = x + w - 26
    d.rectangle([tx, y + 10, tx + 12, y + h - 14], fill=(240, 240, 240))
    d.ellipse([tx - 5, y + h - 26, tx + 17, y + h - 4], fill=(220, 60, 50))
    d.rectangle([tx + 4, y + 16, tx + 8, y + h - 16], fill=(220, 60, 50))
    for i in range(3):
        wx = x + 12 + i * 10
        d.line([wx, y + h - 12, wx + 4, y + h - 26], fill=(240, 140, 60), width=2)


def sc_eu(d, x, y, w, h):
    scene_box(d, x, y, w, h, (24, 44, 92))  # EU blue
    cx, cy = x + w * 0.32, y + h * 0.5
    for i in range(12):
        import math
        a = i * math.pi / 6 - math.pi / 2
        sx = cx + 44 * math.cos(a)
        sy = cy + 40 * math.sin(a)
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(250, 210, 60))
    # passport / visa stamp, right
    px = x + w * 0.62
    d.rectangle([px, y + 12, px + 62, y + h - 12], fill=(240, 238, 230))
    d.rectangle([px + 6, y + 18, px + 56, y + 30], fill=(24, 44, 92))
    d.text((px + 10, y + 21), "VISA", font=font(SANS_B, 9), fill=(255, 255, 255))
    d.line([px + 6, y + 40, px + 56, y + 40], fill=(180, 180, 170), width=1)
    d.line([px + 6, y + 50, px + 56, y + 50], fill=(180, 180, 170), width=1)
    d.ellipse([px + 18, y + 56, px + 44, y + 78], outline=(176, 32, 32), width=3)
    d.line([px + 24, y + 62, px + 38, y + 72], fill=(176, 32, 32), width=3)
    d.line([px + 38, y + 62, px + 24, y + 72], fill=(176, 32, 32), width=3)


def sc_gaza(d, x, y, w, h):
    scene_box(d, x, y, w, h, (120, 140, 165))  # storm grey
    for i in range(14):
        rx = x + 10 + (i * 37) % (w - 20)
        ry = y + 6 + (i * 23) % 30
        d.line([rx, ry, rx - 3, ry + 12], fill=(200, 215, 235), width=2)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(70, 110, 150))
    d.arc([x + 4, y + h - 42, x + w * 0.4, y + h - 14], 180, 360, fill=(220, 240, 250), width=3)
    d.arc([x + w * 0.5, y + h - 40, x + w - 4, y + h - 12], 180, 360, fill=(220, 240, 250), width=3)
    for tx in [14, 78, 138]:
        d.polygon([(x + tx, y + h - 30), (x + tx + 26, y + h - 62),
                   (x + tx + 52, y + h - 30)], fill=(210, 200, 170))
        d.polygon([(x + tx + 26, y + h - 62), (x + tx + 26, y + h - 70),
                   (x + tx + 30, y + h - 62)], fill=(120, 90, 60))
    d.ellipse([x + w - 34, y + 8, x + w - 12, y + 30], fill=(245, 220, 130))


def sc_boat(d, x, y, w, h):
    scene_box(d, x, y, w, h, (150, 185, 215))  # pale sea sky
    d.ellipse([x + w - 36, y + 10, x + w - 12, y + 34], fill=(250, 230, 170))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(40, 95, 135))
    d.arc([x + 6, y + h - 46, x + w * 0.4, y + h - 16], 180, 360, fill=(220, 240, 250), width=3)
    d.arc([x + w * 0.55, y + h - 44, x + w - 6, y + h - 14], 180, 360, fill=(220, 240, 250), width=3)
    # wooden pirogue
    hx = x + w * 0.18
    d.polygon([(hx, y + h - 48), (hx + w * 0.64, y + h - 48),
               (hx + w * 0.58, y + h - 30), (hx + w * 0.06, y + h - 30)], fill=(150, 105, 60))
    for i in range(7):
        px = hx + 12 + i * 18
        d.ellipse([px, y + h - 62, px + 10, y + h - 52], fill=(60, 50, 45))
    d.ellipse([x + w - 42, y + h - 62, x + w - 18, y + h - 38], outline=(220, 60, 50), width=4)
    d.ellipse([x + 14, y + 12, x + 34, y + 32], outline=(220, 60, 50), width=3)


def sc_pope(d, x, y, w, h):
    scene_box(d, x, y, w, h, (200, 215, 235))  # pale sky
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 140, 100))
    # church: nave + tower + cross
    bx = x + w * 0.2
    d.rectangle([bx, y + h - 58, bx + w * 0.5, y + h - 18], fill=(235, 228, 210))
    d.polygon([(bx - 4, y + h - 58), (bx + w * 0.25, y + h - 80),
               (bx + w * 0.5 + 4, y + h - 58)], fill=(200, 90, 70))
    d.rectangle([bx + w * 0.52, y + h - 72, bx + w * 0.62, y + h - 18], fill=(225, 218, 200))
    d.rectangle([bx + w * 0.55, y + h - 88, bx + w * 0.59, y + h - 72], fill=(200, 90, 70))
    d.rectangle([bx + w * 0.53, y + h - 84, bx + w * 0.61, y + h - 80], fill=(200, 90, 70))
    d.ellipse([bx + w * 0.2, y + h - 48, bx + w * 0.3, y + h - 28], fill=(90, 120, 160))
    # candles, right
    for cx in [x + w - 34, x + w - 22]:
        d.rectangle([cx, y + h - 34, cx + 6, y + h - 18], fill=(245, 240, 220))
        d.ellipse([cx + 1, y + h - 42, cx + 5, y + h - 34], fill=(250, 200, 60))
    d.ellipse([x + 12, y + 10, x + 36, y + 34], fill=(250, 230, 170))


def sc_brazil(d, x, y, w, h):
    scene_box(d, x, y, w, h, (180, 205, 230))  # Brasilia sky
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 130, 80))
    # congress: two domes + twin towers
    bx = x + w * 0.14
    d.rectangle([bx, y + h - 34, bx + w * 0.72, y + h - 14], fill=(240, 238, 230))
    d.ellipse([bx + 6, y + h - 56, bx + w * 0.3, y + h - 30], fill=(240, 238, 230))
    d.ellipse([bx + w * 0.42, y + h - 62, bx + w * 0.66, y + h - 30], fill=(240, 238, 230))
    d.rectangle([bx + w * 0.3, y + h - 70, bx + w * 0.36, y + h - 14], fill=(230, 228, 220))
    d.rectangle([bx + w * 0.38, y + h - 70, bx + w * 0.44, y + h - 14], fill=(230, 228, 220))
    for i in range(5):
        cx = bx + 8 + i * ((w * 0.72 - 16) // 5)
        d.rectangle([cx, y + h - 32, cx + 6, y + h - 16], fill=(200, 198, 190))
    d.rectangle([x + 10, y + 10, x + 40, y + 26], fill=(0, 130, 60))
    d.rectangle([x + 10, y + 26, x + 40, y + 42], fill=(255, 210, 0))


def sc_temp(d, x, y, w, h):
    scene_box(d, x, y, w, h, (14, 20, 44))  # dark data panel
    # bar chart: monthly anomalies rising to +2°C
    bars = [0.35, 0.42, 0.38, 0.5, 0.46, 0.55, 0.62, 0.58, 0.72, 0.8, 0.88, 1.0]
    bw = (w - 24) // len(bars)
    base = y + h - 14
    for i, frac in enumerate(bars):
        bx = x + 12 + i * bw
        bh = int((h - 30) * frac)
        col = (230, 90, 60) if i >= 10 else (220, 160, 60)
        d.rectangle([bx, base - bh, bx + bw - 3, base], fill=col)
    # +2°C threshold line
    ly = base - int((h - 30) * 0.88)
    d.line([x + 8, ly, x + w - 8, ly], fill=(255, 255, 255), width=2)
    d.text((x + 10, ly - 14), "+2°C", font=font(SANS_B, 10), fill=(255, 255, 255))
    # thermometer, right
    tx = x + w - 22
    d.rectangle([tx, y + 8, tx + 10, y + h - 12], fill=(240, 240, 240))
    d.ellipse([tx - 4, y + h - 22, tx + 14, y + h - 4], fill=(220, 60, 50))
    d.rectangle([tx + 3, y + 14, tx + 7, y + h - 14], fill=(220, 60, 50))

SCENES = {
    "mall": sc_mall, "train": sc_train, "clipper": sc_clipper, "tower": sc_tower,
    "capitol": sc_capitol, "parliament": sc_parliament, "nepal": sc_nepal,
    "quake": sc_quake, "haiti": sc_haiti, "court": sc_court, "jets": sc_jets,
    "ships": sc_ships, "market": sc_market, "elnino": sc_elnino, "eu": sc_eu,
    "gaza": sc_gaza, "boat": sc_boat, "pope": sc_pope, "brazil": sc_brazil,
    "temp": sc_temp,
}

# ------------------------------------------------------------- card content
HEROES = [
    dict(n=1, scene="mall", kicker="UKRAINE · WAR", tag="25 KILLED",
         head="Ukraine counts 25 dead from Wednesday's strikes",
         deck="German embassy and National Opera hit in Kyiv; 90+ hurt. Thursday: an Obolon mall strike kills 4 more.",
         src="BBC · REUTERS", status="CONFIRMED"),
    dict(n=2, scene="train", kicker="CHINA · NORTH KOREA", tag="VISIT ENDS",
         head="Kim Jong Un ends China state visit, heads home",
         deck="Expected back Thursday after talks with Xi.",
         src="YONHAP · BLOOMBERG", status="REPORTED"),
    dict(n=3, scene="clipper", kicker="SPACE · SCIENCE", tag="20:14 UTC",
         head="Europa Clipper skims past Earth tonight",
         deck="Closest approach west of Africa, ~3,200 km out.",
         src="NASA JPL", status="OFFICIAL"),
]

GRID = [
    dict(n=4, scene="court", kicker="SOUTH KOREA · JUSTICE", tag="5 YEARS",
         head="Kim Keon Hee 5-year term upheld",
         deck="Supreme Court finalises 5 years for gifts-for-favours; 9 in all.",
         src="KOREA TIMES", status="OFFICIAL"),
    dict(n=5, scene="capitol", kicker="UNITED STATES · TECH", tag="10:00 ET",
         head="Nvidia's Huang faces Senate on chips",
         deck="Banking Committee asks if AI chips slipped past export curbs.",
         src="AP · US SENATE", status="TODAY"),
    dict(n=6, scene="parliament", kicker="INDIA · POLITICS", tag="3 BILLS",
         head="India passes delimitation bills",
         deck="Parliament votes to redraw seats and expand assemblies by half.",
         src="THE HINDU", status="CONFIRMED"),
    dict(n=7, scene="nepal", kicker="NEPAL · DISASTER", tag="3,915 DEAD",
         head="Nepal declares 3,915 flood missing dead",
         deck="Missing since the August floods are declared dead; toll now 5,366.",
         src="KYODO · RNZ", status="REPORTED"),
    dict(n=8, scene="pope", kicker="VATICAN · WEST BANK", tag="LEO XIV",
         head="Pope condemns West Bank church attacks",
         deck="Calls Taybeh church arson 'racist and anti-Christian'.",
         src="AP · VATICAN NEWS", status="CONFIRMED"),
    dict(n=9, scene="elnino", kicker="CLIMATE", tag="STRONGEST",
         head="UN: this El Niño is the strongest on record",
         deck="WMO expects it to peak in Dec or Jan and last to at least March 2027.",
         src="WMO · RFI", status="OFFICIAL"),
    dict(n=10, scene="temp", kicker="GLOBAL · CLIMATE", tag="+2°C",
         head="November is first month past 2°C of warming",
         deck="AFP analysis of Copernicus data; daily record of 2.24°C above 1850–1900 on 23 November.",
         src="AFP · COPERNICUS", status="REPORTED"),
    dict(n=11, scene="gaza", kicker="GAZA · STORM", tag="BOY DROWNS",
         head="Winter storm floods Gaza's tent camps",
         deck="A boy of five drowned and 22,500 tents damaged, officials say.",
         src="AL JAZEERA", status="REPORTED"),
    dict(n=12, scene="boat", kicker="AFRICA · MIGRATION", tag="224 FEARED",
         head="Up to 224 feared dead off Mauritania",
         deck="~395 from Senegal for the Canaries; 171 survived. Toll disputed.",
         src="BBC · IOM", status="REPORTED"),
    dict(n=13, scene="market", kicker="MARKETS", tag="−11%",
         head="Salesforce sinks on weak outlook",
         deck="Shares slide pre-market after soft Q4 guidance; AI stocks sold.",
         src="SEEKING ALPHA · CNBC", status="REPORTED"),
]

# -------------------------------------------------------------- card layout
def draw_card(d, c, x, y, w, h, scene_h, head_size, deck_size):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    # draw the scene on its own layer so nothing can spill into the text
    layer = Image.new("RGB", (w - 2, scene_h), (255, 255, 255))
    ld = ImageDraw.Draw(layer)
    SCENES[c["scene"]](ld, 0, 0, w - 2, scene_h)
    img.paste(layer, (x + 1, y + 1))
    # red tag, bottom-right of the scene
    tf = font(SANS_B, 10 if h > 200 else 9)
    tw = d.textlength(c["tag"], font=tf)
    d.rectangle([x + w - tw - 14, y + scene_h - 20, x + w - 1, y + scene_h - 1], fill=RED)
    d.text((x + w - tw - 8, y + scene_h - 17), c["tag"], font=tf, fill=(255, 255, 255))
    badge(d, x + 16, y + 16, c["n"], r=12 if h > 200 else 10)
    ty = y + scene_h + 6
    d.text((x + 8, ty), c["kicker"], font=font(SANS_B, 9 if h > 200 else 8), fill=RED)
    ty += 13 if h > 200 else 11
    ty = text_block(d, x + 8, ty, w - 16, c["head"], font(SERIF, head_size), INK,
                    leading=head_size + 3, max_lines=2)
    ty += 2
    ty = text_block(d, x + 8, ty, w - 16, c["deck"], font(SANS, deck_size), (60, 60, 60),
                    leading=deck_size + 4, max_lines=1 if h > 200 else 2)
    # source + status pill pinned to the card bottom
    by = y + h - 14
    d.text((x + 8, by), c["src"], font=font(SANS, 8), fill=GREY)
    sw = d.textlength(c["status"], font=font(SANS_B, 8)) + 12
    d.rounded_rectangle([x + w - sw - 8, by - 2, x + w - 8, by + 12], radius=7,
                        fill=(20, 110, 60) if c["status"] == "CONFIRMED" else NAVY2)
    d.text((x + w - sw - 2, by + 1), c["status"], font=font(SANS_B, 8), fill=(255, 255, 255))


# heroes: 3 cards, 176–426
for i, c in enumerate(HEROES):
    draw_card(d, c, 8 + i * 340, 176, 328, 250, 140, 25, 12)

# grid: 10 cards, 2 rows x 5
for i, c in enumerate(GRID):
    row, col = divmod(i, 5)
    draw_card(d, c, 8 + col * 204, 434 + row * 158, 196, 150, 56, 14, 10)

# ------------------------------------------------------------------- bottom
# map (left) + ALSO list (right), 750–884
d.text((12, 750), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=RED)
d.rectangle([8, 768, 296, 884], fill=(232, 238, 244), outline=LINE, width=1)
# dotted world map: rough continents as dot grids
for cx0, cy0, cw, ch in [(20, 790, 52, 30), (86, 782, 40, 26), (140, 792, 56, 34),
                          (206, 786, 52, 30), (246, 816, 34, 22), (96, 822, 30, 18)]:
    for gx in range(cx0, cx0 + cw, 7):
        for gy in range(cy0, cy0 + ch, 7):
            if ((gx * 7 + gy * 13) % 5) < 3:
                d.ellipse([gx, gy, gx + 3, gy + 3], fill=(150, 165, 150))
pins = [(52, 802, "1"), (150, 808, "2"), (236, 810, "3"), (60, 848, "4"),
        (150, 846, "5"), (196, 822, "6"), (262, 848, "7"), (100, 862, "8"),
        (180, 862, "9"), (216, 852, "10"), (240, 836, "11"), (120, 810, "12")]
for px, py, lab in pins:
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
    d.text((px - 2, py - 5), lab, font=font(SANS_B, 7), fill=(255, 255, 255))
d.text((12, 872), "PINS 1–12 · 13 flies by Earth, not pinned", font=font(SANS, 8), fill=GREY)

# ALSO list
ALSO = [
    ("US DATA", "Jobless claims 181,000, lowest in 57½ years", "REUTERS"),
    ("US COURT", "Supreme Court rejects Maine vaccine challenge", "NPR"),
    ("CHESS", "Gukesh–Sindarov Game 8 drawn; Sindarov leads 5–3", "CHESSWORLD.NET"),
    ("SPORT", "U-17 World Cup: Morocco, Mali, Senegal advance", "AFRICANEWS"),
    ("US SENATE", "Epstein files bill passes unanimously", "AP"),
    ("SUDAN", "Sudan welcomes UAE's exit from Quad peace group", "AL JAZEERA"),
    ("LEBANON", "UN: war crimes in Lebanon, both sides", "UN · OHCHR"),
    ("SENEGAL", "Navy rescues 1,350 migrants from nine boats", "AFRICANEWS"),
    ("DR CONGO", "Drone attacks overwhelm hospital in the east", "AFRICANEWS"),
    ("AUSTRALIA", "Sydney tops 38°C as heatwave hits the south", "WEATHERNEWS"),
    ("AUSTRALIA", "M5.3 quake shakes Mackay, Queensland", "ABC AUSTRALIA"),
    ("SAUDI ARABIA", "Houthi missile debris hits Riyadh tower", "AL JAZEERA"),
    ("US WEATHER", "California storm eases after deadly floods", "BLOOMBERG"),
    ("HAITI", "Salvadoran troops move on Haiti's gangs", "REUTERS"),
    ("BRAZIL", "Brazil adds public security to constitution", "EXAME"),
    ("EUROPE", "EU ministers agree to squeeze Russian visas", "KYIV INDEPENDENT"),
    ("CAMBODIA", "3 ships seized with N. Korean cargo", "KOREA HERALD"),
    ("UKRAINE", "Kyiv mall strike kills 4 in new attack", "REUTERS"),
]
d.text((312, 750), "ALSO ON THURSDAY 3 DECEMBER", font=font(SANS_B, 12), fill=RED)
d.text((W - 16 - d.textlength("18 MORE", font=font(SANS_B, 11)), 751),
       "18 MORE", font=font(SANS_B, 11), fill=GREY)
for i, (place, item, src) in enumerate(ALSO):
    col = 0 if i < 9 else 1
    ax = 312 if col == 0 else 664
    row = i % 9
    yy = 768 + row * 13
    num = f"{14 + i}."
    d.text((ax, yy), num, font=font(SANS_B, 9), fill=RED)
    px = ax + 22
    d.text((px, yy), place, font=font(SANS_B, 9), fill=INK)
    rest = f" {item} — {src}"
    # trim the item so the line never runs into the next column
    maxw = 326 - d.textlength(place + " ", font=font(SANS_B, 9))
    f9 = font(SANS, 8)
    while d.textlength(rest, font=f9) > maxw and len(rest) > 12:
        rest = rest[: rest.rfind(" ", 0, len(rest) - 4)] + "…"
    d.text((px + d.textlength(place + " ", font=font(SANS_B, 9)), yy),
           rest, font=f9, fill=(50, 50, 50))

# -------------------------------------------------------------- DATE CHECK
d.rectangle([8, 892, W - 8, 972], outline=RED, width=2, fill=(255, 246, 246))
d.text((16, 898), "DATE CHECK — THESE ARE NOT 3 DECEMBER", font=font(SANS_B, 11), fill=RED)
dc = ("Spain voted 29 Nov  ·  Buffett dies at 96 — 1 Dec  ·  Estonia shuts Russia crossings — 1 Dec  ·  "
      "Duterte ICC trial opens — 30 Nov  ·  Kharkiv bus-station strike — 2 Dec  ·  MLB lockout — 2 Dec  ·  "
      "Iran blockade vow — 2 Dec  ·  Sri Lanka floods — 2 Dec  ·  Hormuz tanker hit — 2 Dec")
text_block(d, 16, 916, W - 32, dc, font(SANS, 11), (70, 30, 30), leading=15, max_lines=3)

# ------------------------------------------------------------------- footer
d.text((16, 982), "Every story above happened or was first reported on Thursday 3 December 2026 "
                  "(any time zone). Scenes are drawn, not photographs.",
       font=font(SANS, 10), fill=GREY)
d.text((16, 1000), "CONFIRMED: 2+ outlets  ·  REPORTED: one outlet  ·  OFFICIAL: authority's word  ·  "
                   "TODAY: happens today  ·  FORECAST: scheduled",
       font=font(SANS, 10), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
