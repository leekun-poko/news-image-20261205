"""Draw the one-image summary of Saturday 5 December 2026 world news.

Layout, top to bottom: a navy masthead naming the day, a strip of
the day's big numbers, a region band with story counts, three large
scene cards for the lead stories (each with an article paragraph, a
WHY IT MATTERS line and a verification badge), ten smaller scene
cards in story order, the remaining 23 stories as sourced briefs,
then a bottom band with a world map (numbered pins) beside the
checked-and-excluded box, a UTC timeline strip and a footer.

The map land comes from land_data.RINGS (Natural Earth 110m,
simplified and packed by build_land_data.py); everything else is
drawn with Pillow primitives in this file.
"""
from PIL import Image, ImageDraw, ImageFont

from day_data import BADGES, BIG_NUMBERS, EXCLUDED, PINS, REGIONS, SHORT, STORIES, TIMELINE, WHY
from land_data import RINGS

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
MUTED = (96, 104, 112)
NAVY = (16, 36, 62)
GOLD = (201, 154, 39)
CARD = (255, 254, 249)
LINE = (203, 196, 178)
SEA = (206, 226, 238)
LAND = (238, 231, 199)

REGION_COLORS = dict(REGIONS)
BY_NUM = {s[0]: s for s in STORIES}

FONT_DIR = "/usr/share/fonts/truetype/liberation/"


def bold(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSans-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSerif-Bold.ttf", size)


def regular(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSans-Regular.ttf", size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, font, fill, width, leading, max_lines=None):
    lines = wrap(draw, text, font, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=font) > width:
            last = last[:-1]
        lines[-1] = last + "…"
    y = xy[1]
    for line in lines:
        draw.text((xy[0], y), line, font=font, fill=fill)
        y += leading
    return y


def badge(draw, x, y, label):
    f = bold(8)
    tw = draw.textlength(label, font=f)
    draw.rounded_rectangle([x, y, x + tw + 10, y + 12], 3, fill=NAVY)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 226, 150))
    return tw + 10


# ---------------------------------------------------------------- scenes
def scene_base(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = 28
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        ya = y0 + (y1 - y0) * i // steps
        yb = y0 + (y1 - y0) * (i + 1) // steps
        draw.rectangle([x0, ya, x1, yb], fill=c)
    draw.rectangle(box, outline=(120, 120, 120))


def sc_strike(d, b):
    scene_base(d, b, (24, 30, 58), (96, 62, 66))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    for i, bx in enumerate(range(int(x0 + w * 0.06), int(x1 - w * 0.08), int(w * 0.13))):
        bh = h * (0.34 + 0.1 * (i % 3))
        d.rectangle([bx, y1 - bh, bx + w * 0.09, y1], fill=(38, 40, 52))
        for wy in range(int(y1 - bh + 4), int(y1 - 5), 7):
            d.point((bx + 3, wy), fill=(255, 214, 120))
    ex, ey = x0 + w * 0.66, y0 + h * 0.34
    for r in (13, 9, 5):
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 150, 60) if r > 8 else (255, 214, 120))
    d.line([x0 + w * 0.16, y0 + h * 0.10, ex - 8, ey - 3], fill=(255, 190, 120), width=2)
    d.line([x0 + w * 0.30, y0 + h * 0.06, ex - 4, ey - 8], fill=(230, 230, 230), width=1)
    d.rectangle([x0, y1 - 3, x1, y1], fill=(20, 20, 26))


def sc_fire(d, b):
    scene_base(d, b, (70, 44, 40), (150, 84, 52))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y1 - h * 0.16, x1, y1], fill=(52, 40, 34))
    for fx in (0.22, 0.45, 0.68):
        cx, base = x0 + w * fx, y1 - h * 0.14
        for r, c in ((13, (214, 84, 30)), (9, (240, 130, 40)), (5, (255, 196, 84))):
            d.polygon([(cx - r, base), (cx + r, base), (cx, base - r * 2.2)], fill=c)
    for sx in (0.3, 0.58, 0.8):
        cx = x0 + w * sx
        d.ellipse([cx - 7, y0 + h * 0.10, cx + 9, y0 + h * 0.30], fill=(110, 104, 100))
    for px in (0.12, 0.88):
        cx = x0 + w * px
        d.ellipse([cx - 2, y1 - h * 0.34, cx + 2, y1 - h * 0.28], fill=(24, 24, 24))
        d.line([cx, y1 - h * 0.28, cx, y1 - h * 0.14], fill=(24, 24, 24), width=2)


def sc_nuclear(d, b):
    scene_base(d, b, (64, 84, 108), (168, 178, 188))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tx = x0 + w * 0.30
    d.polygon([(tx, y1 - h * 0.12), (tx + w * 0.10, y1 - h * 0.12),
               (tx + w * 0.07, y0 + h * 0.30), (tx + w * 0.03, y0 + h * 0.30)], fill=(196, 200, 204))
    d.ellipse([tx + w * 0.015, y0 + h * 0.24, tx + w * 0.085, y0 + h * 0.34], fill=(214, 218, 222))
    for i in range(3):
        cx = tx + w * 0.05 + (i - 1) * 9
        d.ellipse([cx - 8, y0 + h * 0.06 - i * 2, cx + 10, y0 + h * 0.20], fill=(226, 120, 70) if i == 1 else (150, 150, 150))
    d.rectangle([x0 + w * 0.55, y1 - h * 0.42, x0 + w * 0.86, y1 - h * 0.12], fill=(120, 128, 138))
    cx, cy, r = x0 + w * 0.70, y1 - h * 0.27, 8
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(250, 200, 40), width=2)
    d.polygon([(cx, cy), (cx - r, cy - r // 2), (cx - r // 3, cy + r // 4)], fill=(250, 200, 40))
    d.polygon([(cx, cy), (cx + r // 3, cy + r // 4), (cx + r, cy - r // 2)], fill=(250, 200, 40))
    d.polygon([(cx, cy), (cx - r // 3, cy + r), (cx + r // 3, cy + r)], fill=(250, 200, 40))


def sc_elnino(d, b):
    scene_base(d, b, (28, 84, 140), (240, 150, 70))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.ellipse([x0 + w * 0.66, y0 + h * 0.08, x0 + w * 0.86, y0 + h * 0.34], fill=(255, 196, 84))
    for row in range(3):
        yy = y1 - h * (0.34 - row * 0.11)
        for xx in range(int(x0 + 4), int(x1 - 8), 16):
            d.arc([xx, yy - 5, xx + 14, yy + 5], 0, 180, fill=(230, 244, 252), width=2)
    tx = x0 + w * 0.16
    d.rounded_rectangle([tx, y0 + h * 0.14, tx + 9, y1 - h * 0.22], 4, outline=(255, 255, 255), width=2)
    d.rectangle([tx + 2, y0 + h * 0.34, tx + 7, y1 - h * 0.24], fill=(238, 70, 50))
    d.ellipse([tx - 4, y1 - h * 0.30, tx + 13, y1 - h * 0.12], fill=(238, 70, 50))
    d.text((x0 + w * 0.34, y0 + h * 0.16), "+3.7°", font=bold(int(h * 0.30)), fill=(255, 240, 200))


def sc_flood(d, b):
    scene_base(d, b, (86, 104, 122), (140, 152, 160))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    for i in range(14):
        rx = x0 + (i * 37) % int(w)
        d.line([rx, y0 + (i * 13) % int(h * 0.4), rx - 3, y0 + (i * 13) % int(h * 0.4) + 8], fill=(210, 226, 238))
    for fx in (0.14, 0.44, 0.74):
        cx, base = x0 + w * fx, y1 - h * 0.30
        d.polygon([(cx - w * 0.11, base), (cx + w * 0.11, base), (cx, base - h * 0.30)], fill=(196, 178, 140))
        d.line([cx, base - h * 0.30, cx, base], fill=(120, 104, 74), width=2)
    d.rectangle([x0, y1 - h * 0.30, x1, y1], fill=(70, 110, 140))
    for row in range(2):
        yy = y1 - h * (0.22 - row * 0.10)
        for xx in range(int(x0 + 3), int(x1 - 8), 15):
            d.arc([xx, yy - 4, xx + 13, yy + 4], 0, 180, fill=(214, 234, 246), width=2)


def sc_train(d, b):
    scene_base(d, b, (40, 52, 84), (120, 96, 84))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    ty = y1 - h * 0.52
    d.rounded_rectangle([x0 + w * 0.06, ty, x0 + w * 0.72, ty + h * 0.30], 5, fill=(172, 40, 44))
    d.rectangle([x0 + w * 0.06, ty, x0 + w * 0.72, ty + 6], fill=(240, 220, 170))
    for i in range(5):
        wx = x0 + w * (0.11 + i * 0.11)
        d.rectangle([wx, ty + 10, wx + w * 0.07, ty + 20], fill=(255, 236, 170))
    d.polygon([(x0 + w * 0.72, ty + 4), (x0 + w * 0.84, ty + h * 0.16), (x0 + w * 0.72, ty + h * 0.30)], fill=(140, 32, 36))
    d.rectangle([x0, y1 - h * 0.20, x1, y1 - h * 0.17], fill=(60, 56, 52))
    for xx in range(int(x0 + 4), int(x1 - 4), 14):
        d.line([xx, y1 - h * 0.20, xx, y1 - h * 0.10], fill=(90, 84, 78))
    d.rectangle([x0 + w * 0.60, y0 + h * 0.06, x0 + w * 0.97, y0 + h * 0.24], fill=(16, 36, 62))
    d.text((x0 + w * 0.63, y0 + h * 0.09), "BEIJING →", font=bold(int(h * 0.15)), fill=(255, 214, 90))


def sc_bank(d, b):
    scene_base(d, b, (226, 230, 236), (188, 198, 210))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.polygon([(x0 + w * 0.08, y0 + h * 0.28), (x0 + w * 0.44, y0 + h * 0.08), (x0 + w * 0.80, y0 + h * 0.28)], fill=(120, 128, 140))
    for i in range(4):
        cx = x0 + w * (0.14 + i * 0.16)
        d.rectangle([cx, y0 + h * 0.32, cx + w * 0.07, y1 - h * 0.20], fill=(240, 242, 246))
    d.rectangle([x0 + w * 0.06, y1 - h * 0.20, x0 + w * 0.82, y1 - h * 0.13], fill=(120, 128, 140))
    pts = [(x0 + w * 0.55, y1 - h * 0.30), (x0 + w * 0.68, y1 - h * 0.42),
           (x0 + w * 0.78, y1 - h * 0.40), (x0 + w * 0.92, y1 - h * 0.62)]
    d.line(pts, fill=(198, 40, 40), width=3)
    d.polygon([(x0 + w * 0.92, y1 - h * 0.62), (x0 + w * 0.85, y1 - h * 0.60), (x0 + w * 0.90, y1 - h * 0.52)], fill=(198, 40, 40))
    d.text((x0 + w * 0.60, y0 + h * 0.06), "6%", font=bold(int(h * 0.26)), fill=(150, 26, 30))


def sc_tanker(d, b):
    scene_base(d, b, (36, 84, 128), (96, 148, 180))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    sy = y1 - h * 0.34
    d.polygon([(x0 + w * 0.10, sy), (x0 + w * 0.78, sy), (x0 + w * 0.70, sy + h * 0.16), (x0 + w * 0.18, sy + h * 0.16)], fill=(52, 56, 62))
    d.rectangle([x0 + w * 0.16, sy - h * 0.12, x0 + w * 0.70, sy], fill=(84, 88, 94))
    d.rectangle([x0 + w * 0.60, sy - h * 0.26, x0 + w * 0.70, sy - h * 0.12], fill=(210, 214, 218))
    d.polygon([(x0 + w * 0.80, sy + h * 0.02), (x0 + w * 0.94, sy + h * 0.02), (x0 + w * 0.90, sy + h * 0.12), (x0 + w * 0.82, sy + h * 0.12)], fill=(240, 150, 50))
    d.line([x0 + w * 0.74, sy - h * 0.02, x0 + w * 0.83, sy + h * 0.02], fill=(255, 255, 255), width=2)
    for row in range(2):
        yy = y1 - h * (0.20 - row * 0.09)
        for xx in range(int(x0 + 3), int(x1 - 8), 15):
            d.arc([xx, yy - 4, xx + 13, yy + 4], 0, 180, fill=(220, 240, 250), width=2)


def sc_kennedy(d, b):
    scene_base(d, b, (196, 208, 220), (150, 168, 186))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0 + w * 0.08, y1 - h * 0.52, x0 + w * 0.78, y1 - h * 0.14], fill=(240, 240, 238))
    for i in range(6):
        cx = x0 + w * (0.12 + i * 0.105)
        d.rectangle([cx, y1 - h * 0.52, cx + w * 0.045, y1 - h * 0.14], fill=(206, 208, 210))
    d.rectangle([x0 + w * 0.05, y1 - h * 0.58, x0 + w * 0.81, y1 - h * 0.52], fill=(250, 250, 248))
    d.line([x0 + w * 0.86, y1 - h * 0.14, x0 + w * 0.86, y0 + h * 0.10], fill=(150, 60, 40), width=3)
    d.line([x0 + w * 0.86, y0 + h * 0.10, x0 + w * 0.60, y0 + h * 0.10], fill=(150, 60, 40), width=3)
    d.line([x0 + w * 0.64, y0 + h * 0.10, x0 + w * 0.64, y0 + h * 0.24], fill=(90, 90, 90), width=1)
    d.rectangle([x0 + w * 0.58, y0 + h * 0.24, x0 + w * 0.70, y0 + h * 0.32], outline=(90, 90, 90))
    d.rectangle([x0, y1 - h * 0.14, x1, y1], fill=(120, 140, 120))


def sc_chip(d, b):
    scene_base(d, b, (18, 26, 44), (34, 48, 74))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    cx0, cy0 = x0 + w * 0.30, y0 + h * 0.20
    cx1, cy1 = x0 + w * 0.62, y1 - h * 0.20
    for i in range(4):
        yy = cy0 + (cy1 - cy0) * i / 3
        d.line([cx0 - 12, yy, cx0, yy], fill=(140, 190, 230), width=2)
        d.line([cx1, yy, cx1 + 12, yy], fill=(140, 190, 230), width=2)
        xx = cx0 + (cx1 - cx0) * i / 3
        d.line([xx, cy0 - 10, xx, cy0], fill=(140, 190, 230), width=2)
        d.line([xx, cy1, xx, cy1 + 10], fill=(140, 190, 230), width=2)
    d.rectangle([cx0, cy0, cx1, cy1], fill=(52, 110, 170), outline=(170, 220, 250), width=2)
    d.rectangle([cx0 + 10, cy0 + 8, cx1 - 10, cy1 - 8], outline=(170, 220, 250))
    pts = [(x0 + w * 0.70, y1 - h * 0.30), (x0 + w * 0.78, y1 - h * 0.44), (x0 + w * 0.86, y1 - h * 0.40), (x0 + w * 0.95, y1 - h * 0.58)]
    d.line(pts, fill=(255, 120, 100), width=2)
    d.text((x0 + w * 0.68, y0 + h * 0.08), "EXPORT?", font=bold(int(h * 0.15)), fill=(255, 190, 160))


def sc_rings(d, b):
    scene_base(d, b, (240, 238, 230), (214, 210, 198))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0 + w * 0.08, y1 - h * 0.18, x0 + w * 0.92, y1 - h * 0.12], fill=(120, 110, 96))
    for i in range(5):
        cx = x0 + w * (0.14 + i * 0.17)
        d.rectangle([cx, y0 + h * 0.20, cx + w * 0.05, y1 - h * 0.18], fill=(228, 226, 220))
    for cxr, col in ((0.40, (201, 154, 39)), (0.56, (150, 150, 160))):
        cx, cy, r = x0 + w * cxr, y0 + h * 0.52, int(h * 0.20)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=4)
    d.line([x0 + w * 0.70, y0 + h * 0.22, x0 + w * 0.84, y0 + h * 0.40], fill=(90, 70, 40), width=4)
    d.rectangle([x0 + w * 0.80, y0 + h * 0.36, x0 + w * 0.90, y0 + h * 0.46], fill=(120, 92, 50))


def sc_bars(d, b):
    scene_base(d, b, (120, 128, 140), (84, 92, 108))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.polygon([(x0 + w * 0.10, y0 + h * 0.24), (x0 + w * 0.50, y0 + h * 0.06), (x0 + w * 0.90, y0 + h * 0.24)], fill=(226, 228, 230))
    d.rectangle([x0 + w * 0.10, y0 + h * 0.24, x0 + w * 0.90, y0 + h * 0.30], fill=(200, 202, 206))
    for i in range(7):
        cx = x0 + w * (0.16 + i * 0.115)
        d.rectangle([cx, y0 + h * 0.30, cx + 4, y1 - h * 0.08], fill=(40, 44, 52))
    d.rectangle([x0 + w * 0.10, y0 + h * 0.52, x0 + w * 0.90, y0 + h * 0.57], fill=(40, 44, 52))


def sc_church(d, b):
    scene_base(d, b, (70, 92, 130), (150, 168, 190))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    cx = x0 + w * 0.42
    d.pieslice([cx - w * 0.20, y0 + h * 0.16, cx + w * 0.20, y0 + h * 0.62], 180, 360, fill=(226, 222, 210))
    d.rectangle([cx - w * 0.20, y0 + h * 0.38, cx + w * 0.20, y1 - h * 0.10], fill=(214, 210, 198))
    for i in range(4):
        wx = cx - w * 0.15 + i * w * 0.085
        d.rectangle([wx, y0 + h * 0.48, wx + w * 0.045, y1 - h * 0.16], fill=(120, 130, 150))
    d.line([cx, y0 + h * 0.02, cx, y0 + h * 0.14], fill=(250, 220, 130), width=3)
    d.line([cx - 5, y0 + h * 0.06, cx + 5, y0 + h * 0.06], fill=(250, 220, 130), width=3)
    d.rectangle([x0 + w * 0.66, y0 + h * 0.34, x0 + w * 0.90, y1 - h * 0.16], fill=(244, 240, 228), outline=(150, 140, 110))
    for i in range(3):
        yy = y0 + h * (0.44 + i * 0.13)
        d.line([x0 + w * 0.70, yy, x0 + w * 0.86, yy], fill=(120, 116, 100), width=2)


SCENES = [sc_strike, sc_fire, sc_nuclear, sc_elnino, sc_flood, sc_train,
          sc_bank, sc_tanker, sc_kennedy, sc_chip, sc_rings, sc_bars, sc_church]


# ---------------------------------------------------------------- layout
def card_frame(d, box):
    d.rounded_rectangle(box, 4, fill=CARD, outline=LINE, width=1)


def lead_card(d, num, y):
    n, region, head, detail, src = BY_NUM[num]
    x0, x1 = 14, 1010
    card_frame(d, [x0, y, x1, y + 68])
    SCENES[num - 1](d, [x0 + 6, y + 6, x0 + 150, y + 62])
    tx = x0 + 162
    d.text((tx, y + 5), f"{num}. {head}", font=bold(15), fill=INK)
    d.text((tx + d.textlength(f"{num}. {head}", font=bold(15)) + 8, y + 8),
           region, font=bold(8), fill=REGION_COLORS[region])
    yy = draw_wrapped(d, (tx, y + 24), detail, regular(10), (52, 58, 66), x1 - tx - 10, 12, max_lines=2)
    d.text((tx, y + 50), "WHY IT MATTERS: " + WHY[num], font=bold(9), fill=(150, 90, 10))
    bw = badge(d, x1 - 92, y + 50, BADGES[num])
    d.text((x1 - 98 - d.textlength(src, font=regular(8)), y + 52), src, font=regular(8), fill=MUTED)


def mid_card(d, num, x, y, w):
    n, region, head, detail, src = BY_NUM[num]
    card_frame(d, [x, y, x + w, y + 88])
    SCENES[num - 1](d, [x + 4, y + 4, x + w - 4, y + 34])
    d.text((x + 5, y + 37), f"{num}.", font=bold(10), fill=REGION_COLORS[region])
    draw_wrapped(d, (x + 24, y + 37), head, bold(9), INK, w - 28, 10, max_lines=2)
    draw_wrapped(d, (x + 5, y + 58), SHORT[num], regular(7), (70, 76, 84), w - 10, 9, max_lines=2)
    d.text((x + 5, y + 77), src, font=regular(7), fill=MUTED)
    badge(d, x + w - 76, y + 76, BADGES[num])


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    py = y0 + (82.0 - lat) / 130.0 * (y1 - y0)
    return px, py


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SEA, outline=LINE)
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    for ring in RINGS:
        pts = []
        for i in range(0, len(ring), 4):
            gx = digits.index(ring[i]) * 36 + digits.index(ring[i + 1])
            gy = digits.index(ring[i + 2]) * 36 + digits.index(ring[i + 3])
            lon = gx / 2.0 - 180.0
            lat = 85.0 - gy / 2.0
            pts.append(project(lon, lat, box))
        if len(pts) >= 3:
            d.polygon(pts, fill=LAND, outline=(178, 168, 138))
    placed = []
    order = list(range(1, 14)) + list(range(14, 37))
    for num in order:
        lon, lat, _place = PINS[num]
        cx, cy = project(lon, lat, box)
        big = num <= 13
        r = 9 if big else 5
        lx, ly = cx, cy
        for rad in (0, 12, 20, 30, 42):
            done = False
            for ang in range(0, 360, 45):
                import math
                nx = cx + rad * math.cos(math.radians(ang))
                ny = cy + rad * math.sin(math.radians(ang)) * 0.7
                if any(abs(nx - px) < (r + pr) and abs(ny - py) < (r + pr) for px, py, pr in placed):
                    continue
                lx, ly, done = nx, ny, True
                break
            if done:
                break
        if (lx, ly) != (cx, cy):
            d.line([cx, cy, lx, ly], fill=(120, 90, 20), width=1)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(190, 30, 30))
        d.ellipse([lx - r, ly - r, lx + r, ly + r], fill=NAVY if big else (90, 96, 104),
                  outline=(255, 214, 90) if big else (230, 230, 230), width=2 if big else 1)
        label = str(num)
        f = bold(9 if big else 6)
        tw = d.textlength(label, font=f)
        d.text((lx - tw / 2, ly - (5 if big else 3)), label, font=f, fill=(255, 255, 255))
        placed.append((lx, ly, r + 2))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 62], fill=NAVY)
    d.text((18, 12), "THE WORLD IN ONE DAY", font=serif(36), fill=(255, 255, 255))
    d.text((1010, 8), "SATURDAY", font=bold(15), fill=GOLD, anchor="ra")
    d.text((1010, 28), "5 DECEMBER 2026", font=bold(20), fill=(255, 255, 255), anchor="ra")
    d.rectangle([0, 62, W, 80], fill=GOLD)
    d.text((18, 66), "36 STORIES · 6 REGIONS · EVERY STORY SOURCED AND DATE-CHECKED",
           font=bold(12), fill=NAVY)
    d.text((1010, 66), "ONE IMAGE · THE WHOLE DAY", font=bold(12), fill=NAVY, anchor="ra")

    # big numbers
    y = 88
    d.text((16, y + 8), "THE DAY\nIN NUMBERS", font=bold(10), fill=NAVY)
    x = 96
    for value, caption in BIG_NUMBERS:
        d.text((x, y), value, font=serif(30), fill=(150, 26, 30))
        draw_wrapped(d, (x, y + 34), caption, regular(8), MUTED, 132, 10, max_lines=2)
        x += 152

    # region band
    y = 146
    counts = {}
    for s in STORIES:
        counts[s[1]] = counts.get(s[1], 0) + 1
    x = 14
    for name, color in REGIONS:
        label = f"{name} {counts.get(name, 0)}"
        tw = d.textlength(label, font=bold(10))
        d.rounded_rectangle([x, y, x + tw + 16, y + 18], 4, fill=color)
        d.text((x + 8, y + 4), label, font=bold(10), fill=(255, 255, 255))
        x += tw + 24

    # lead cards
    y = 172
    for num in (1, 2, 3):
        lead_card(d, num, y)
        y += 74

    # mid cards: 4-13, two rows of five
    y = 400
    for row in range(2):
        for col in range(5):
            num = 4 + row * 5 + col
            mid_card(d, num, 14 + col * 200, y, 192)
        y += 94

    # briefs 14-36: three columns
    y = 592
    d.text((14, y), "THE REST OF THE DAY — IN BRIEF", font=bold(12), fill=NAVY)
    y += 18
    col_w = 332
    for i, num in enumerate(range(14, 37)):
        col, row = divmod(i, 8)
        bx = 14 + col * col_w
        by = y + row * 20
        n, region, head, detail, src = BY_NUM[num]
        d.text((bx, by), f"{num}.", font=bold(9), fill=REGION_COLORS[region])
        draw_wrapped(d, (bx + 22, by), head + f"  ({src})", regular(8), (52, 58, 66),
                     col_w - 26, 10, max_lines=2)

    # map + excluded
    y = 778
    draw_map(d, [14, y, 742, y + 168])
    d.text((18, y + 4), "WHERE IT HAPPENED — PINS 1-36", font=bold(9), fill=NAVY)
    ex = [754, y, 1010, y + 168]
    d.rounded_rectangle(ex, 4, fill=(255, 250, 232), outline=GOLD, width=1)
    d.text((764, y + 6), "CHECKED & LEFT OUT", font=bold(10), fill=(150, 90, 10))
    yy = y + 22
    for item in EXCLUDED:
        yy = draw_wrapped(d, (764, yy), "· " + item, regular(8), (70, 64, 44), 236, 10) + 3
    draw_wrapped(d, (764, yy + 2),
                 "Date discipline: every story above was reported on 5 Dec 2026, or first surfaced in that day's cycle.",
                 bold(8), (150, 90, 10), 236, 10)

    # timeline
    y = 954
    d.line([24, y + 8, 1000, y + 8], fill=LINE, width=2)
    for i, (hh, label) in enumerate(TIMELINE):
        cx = 40 + i * 136
        d.ellipse([cx - 3, y + 5, cx + 3, y + 11], fill=NAVY)
        d.text((cx, y + 14), hh, font=bold(8), fill=NAVY, anchor="ma")
        lx = min(max(cx - 62, 6), W - 130)
        draw_wrapped(d, (lx, y + 26), label, regular(7), MUTED, 124, 9, max_lines=2)

    d.text((14, 1006), "Sources checked 5 Dec 2026: Reuters · AP · AFP · UN News · WMO · Al Jazeera · NHK · Japan Times · Jagran · Manila Times",
           font=regular(8), fill=MUTED)
    img.save("entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
