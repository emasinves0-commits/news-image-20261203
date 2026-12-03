#!/usr/bin/env python3
"""Render news-image-20261203 v6 poster (1024x1024). Fresh code, Pillow only."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/home/hatch/workspace/agency-upgrades/r7/fonts"
GEO = "/home/hatch/workspace/agency-upgrades/r7/data/countries.geo.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry-v6.png")

NAVY = (18, 35, 63); NAVY2 = (27, 51, 88); PAPER = (246, 241, 231)
CARD = (255, 253, 247); INK = (26, 26, 26); GOLD = (201, 162, 39)
RED = (179, 39, 30); TEAL = (14, 124, 107); MUTE = (90, 100, 114)
SKY = (220, 235, 245); LAND = (174, 191, 155); LAND2 = (150, 172, 128)
WHITE = (255, 255, 255); AMBER = (217, 119, 6); GREEN = (21, 128, 61)

RCOL = {"EAST ASIA": RED, "SE ASIA": TEAL, "SOUTH ASIA": AMBER,
        "CENTRAL ASIA": (124, 92, 191), "MIDDLE EAST": (161, 98, 7),
        "EUROPE": (37, 99, 235), "AFRICA": GREEN, "N. AMERICA": (190, 24, 93),
        "OCEANIA": (8, 145, 178), "PACIFIC": (3, 105, 161), "GLOBAL": (71, 85, 105)}

def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

OSW7 = lambda s: F("Oswald-700.ttf", s)
OSW6 = lambda s: F("Oswald-600.ttf", s)
OSW5 = lambda s: F("Oswald-500.ttf", s)
INT8 = lambda s: F("Inter-800.ttf", s)
INT6 = lambda s: F("Inter-600.ttf", s)
INT4 = lambda s: F("Inter-400.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, maxw, lh, fill=INK, maxlines=99):
    lines = wrap(s, font, maxw)[:maxlines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh

def badge(x, y, label, color):
    f = INT8(9)
    w = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], 3, fill=color)
    d.text((x + w / 2, y + 7), label, font=f, fill=WHITE, anchor="mm")
    return x + w

def card(x0, y0, x1, y1, accent=NAVY):
    d.rounded_rectangle([x0, y0, x1, y1], 6, fill=CARD, outline=(205, 198, 182), width=1)
    d.rectangle([x0, y0, x1, y0 + 4], fill=accent)

def pin_num(cx, cy, n, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    d.text((cx, cy + 1), str(n), font=INT8(11 if n < 10 else 10), fill=WHITE, anchor="mm")

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 84], fill=NAVY)
d.rectangle([0, 84, W, 87], fill=GOLD)
text(16, 10, "THURSDAY 3 DECEMBER 2026", OSW7(43), WHITE)
text(17, 58, "THE WORLD IN ONE DAY — EVERY STORY FIRST REPORTED TODAY", OSW5(13), (190, 205, 228))
text(1008, 14, "33 STORIES · 11 REGIONS", OSW6(17), GOLD, anchor="ra")
text(1008, 38, "13 DRAWN SCENES · SOURCES NAMED", INT6(10), (190, 205, 228), anchor="ra")
text(1008, 56, "ALL TIMES AS REPORTED", INT4(10), (150, 168, 196), anchor="ra")

# ---------------------------------------------------------------- timeline
cells = [("02:00 AST", "Riyadh missile intercepted"), ("08:37 KST", "Kim's train heads home"),
         ("11:15 KST", "Kim Keon Hee term final"), ("09:16 AEDT", "Sydney passes 30°C"),
         ("15:28 IST", "Rajya Sabha passes bills"), ("01:05 EAT", "Hakimi keeps crown")]
cw = (W - 28) / 6
for i, (t, s) in enumerate(cells):
    x = 14 + i * cw
    if i: d.line([x - 4, 92, x - 4, 112], fill=(205, 198, 182), width=1)
    text(x + 2, 90, t, INT8(10), RED)
    para(x + 2, 102, s, INT6(9.5), cw - 10, 11, INK, 1)

# ---------------------------------------------------------------- scenes
def scene_train(x0, y0, x1, y1):
    # dawn sky bands
    bands = [(255, 183, 120), (255, 205, 150), (252, 226, 185), (240, 238, 210)]
    bh = (y1 - y0) / len(bands)
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=c)
    # sun
    sx, sy = x0 + (x1 - x0) * 0.78, y0 + (y1 - y0) * 0.34
    d.ellipse([sx - 17, sy - 17, sx + 17, sy + 17], fill=(255, 214, 90), outline=(240, 170, 60), width=2)
    # mountains
    base = y0 + (y1 - y0) * 0.62
    d.polygon([(x0, base), (x0 + 70, base - 34), (x0 + 150, base), (x0 + 230, base - 44),
               (x0 + 320, base), (x0 + 410, base - 30), (x1, base)], fill=(122, 140, 160))
    # river
    d.rectangle([x0, base + 26, x1, y1], fill=(140, 190, 220))
    for i in range(5):
        yy = base + 32 + i * 6
        d.line([x0 + 12 + i * 60, yy, x0 + 52 + i * 60, yy], fill=(200, 228, 245), width=2)
    # bridge deck + truss
    dy = base + 8
    d.rectangle([x0, dy, x1, dy + 5], fill=(70, 80, 95))
    for i in range(9):
        xx = x0 + 14 + i * ((x1 - x0 - 28) / 8)
        d.line([xx, dy, xx + 16, dy + 18], fill=(70, 80, 95), width=2)
        d.line([xx, dy + 18, xx, dy], fill=(70, 80, 95), width=2)
    # train
    tx, ty = x0 + 60, dy - 26
    d.rounded_rectangle([tx, ty, tx + 330, ty + 24], 5, fill=(32, 92, 60), outline=(20, 60, 40), width=2)
    d.rectangle([tx, ty + 15, tx + 330, ty + 19], fill=(214, 48, 49))
    for i in range(9):
        wx = tx + 12 + i * 36
        d.rounded_rectangle([wx, ty + 5, wx + 24, ty + 13], 2, fill=(255, 240, 180))
    d.polygon([(tx + 330, ty + 4), (tx + 356, ty + 12), (tx + 330, ty + 22)], fill=(32, 92, 60), outline=(20, 60, 40))
    for i in range(6):
        wx = tx + 24 + i * 58
        d.ellipse([wx - 5, ty + 22, wx + 5, ty + 32], fill=(40, 40, 40))
    # flags: NK + China on poles at bridge ends
    for fx, kind in [(x0 + 22, "nk"), (x1 - 44, "cn")]:
        d.line([fx, dy, fx, dy - 30], fill=(90, 90, 90), width=2)
        if kind == "nk":
            d.rectangle([fx, dy - 30, fx + 22, dy - 18], fill=(30, 80, 160))
            d.rectangle([fx, dy - 26, fx + 22, dy - 22], fill=(214, 48, 49))
            d.ellipse([fx + 3, dy - 27, fx + 9, dy - 21], fill=WHITE)
        else:
            d.rectangle([fx, dy - 30, fx + 22, dy - 18], fill=(214, 48, 49))
            d.ellipse([fx + 3, dy - 28, fx + 7, dy - 24], fill=(255, 214, 90))

def scene_riyadh(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(16, 26, 52))
    sh = y1 - y0
    for i in range(14):
        sx = x0 + 12 + (i * 53) % int(x1 - x0 - 20); sy = y0 + 5 + (i * 29) % max(6, int(sh * 0.4))
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 230, 250))
    gy = y1 - 3
    # skyline blocks (heights as fractions of scene height)
    hs = [0.42, 0.62, 0.5, 0.74, 0.38, 0.56]
    xx = x0 + 8
    for hf in hs:
        h = sh * hf
        d.rectangle([xx, gy - h, xx + 26, gy], fill=(38, 54, 88))
        wy = gy - h + 4
        while wy < gy - 4:
            d.rectangle([xx + 5, wy, xx + 9, wy + 3], fill=(255, 214, 120))
            d.rectangle([xx + 15, wy, xx + 19, wy + 3], fill=(255, 214, 120))
            wy += 7
        xx += 32
    # Faisaliah-like pyramid tower
    px = x1 - 62
    d.polygon([(px, gy), (px + 16, gy - sh * 0.82), (px + 32, gy)], fill=(48, 66, 102))
    d.ellipse([px + 12, gy - sh * 0.55, px + 20, gy - sh * 0.55 + 7], fill=(255, 214, 120))
    # missile arc + burst
    pts = []
    for i in range(21):
        t = i / 20
        pts.append((x0 + 26 + t * (x1 - x0 - 180), y0 + 26 - math.sin(t * math.pi) * 13 + t * 6))
    for i in range(0, 20, 2):
        d.line([pts[i], pts[i + 1]], fill=(255, 170, 80), width=2)
    bx, by = pts[-1]
    for a in range(8):
        ang = a * math.pi / 4
        d.line([bx, by, bx + 13 * math.cos(ang), by + 13 * math.sin(ang)], fill=(255, 190, 70), width=3)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(255, 230, 150))

def scene_parliament(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(238, 232, 214))
    cx = (x0 + x1) / 2; gy = y1 - 14
    d.arc([cx - 34, gy - 52, cx + 34, gy + 16], 180, 360, fill=(150, 96, 44), width=10)
    d.rectangle([cx - 3, gy - 62, cx + 3, gy - 48], fill=(150, 96, 44))
    d.rectangle([cx - 58, gy - 22, cx + 58, gy - 16], fill=(170, 120, 66))
    for i in range(7):
        xx = cx - 50 + i * 16
        d.rectangle([xx, gy - 16, xx + 6, gy], fill=(190, 145, 92))
    d.rectangle([cx - 62, gy, cx + 62, gy + 4], fill=(150, 96, 44))
    # vote bars
    bx = x0 + 16; by = y0 + 12
    d.rectangle([bx, by, bx + 118, by + 11], fill=TEAL)
    d.rectangle([bx, by + 15, bx + 43, by + 26], fill=RED)
    text(bx + 122, by - 1, "177", INT8(11), TEAL)
    text(bx + 47, by + 14, "65", INT8(11), RED)

def mini_scene(kind, x0, y0, x1, y1):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == "gavel":
        d.rectangle([x0, y0, x1, y1], fill=(240, 230, 214))
        d.rounded_rectangle([cx - 26, cy + 12, cx + 26, cy + 20], 3, fill=(120, 78, 40))
        d.line([cx - 6, cy + 12, cx + 18, cy - 14], fill=(120, 78, 40), width=6)
        d.rounded_rectangle([cx + 8, cy - 24, cx + 34, cy - 10], 3, fill=(150, 96, 44))
        d.rounded_rectangle([cx + 12, cy - 28, cx + 30, cy - 24], 2, fill=(120, 78, 40))
        d.rounded_rectangle([cx + 12, cy - 10, cx + 30, cy - 6], 2, fill=(120, 78, 40))
    elif kind == "chart":
        d.rectangle([x0, y0, x1, y1], fill=(232, 240, 248))
        pts = [(x0 + 14, y1 - 12), (x0 + 50, y1 - 22), (x0 + 82, y1 - 18), (x0 + 116, y1 - 34), (x1 - 16, y0 + 12)]
        d.line(pts, fill=GREEN, width=3)
        for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=GREEN)
        d.polygon([(x1 - 24, y0 + 8), (x1 - 10, y0 + 10), (x1 - 16, y0 + 22)], fill=GREEN)
        d.ellipse([x1 - 40, y0 + 8, x1 - 18, y0 + 30], fill=(255, 214, 90), outline=(200, 150, 40), width=2)
        text(x1 - 29, y0 + 19, "$", INT8(13), (140, 100, 10), anchor="mm")
    elif kind == "trophy":
        d.rectangle([x0, y0, x1, y1], fill=(234, 246, 236))
        d.polygon([(cx - 18, cy - 22), (cx + 18, cy - 22), (cx + 12, cy + 2), (cx - 12, cy + 2)], fill=(255, 196, 40), outline=(200, 150, 40))
        d.arc([cx - 30, cy - 22, cx - 12, cy - 2], 90, 270, fill=(200, 150, 40), width=3)
        d.arc([cx + 12, cy - 22, cx + 30, cy - 2], 270, 90, fill=(200, 150, 40), width=3)
        d.rectangle([cx - 4, cy + 2, cx + 4, cy + 10], fill=(200, 150, 40))
        d.rectangle([cx - 14, cy + 10, cx + 14, cy + 16], fill=(160, 110, 30))
        d.ellipse([x0 + 16, y1 - 24, x0 + 38, y1 - 2], fill=WHITE, outline=(120, 120, 120), width=2)
        d.polygon([(x0 + 22, y1 - 18), (x0 + 32, y1 - 18), (x0 + 27, y1 - 9)], fill=(60, 60, 60))
    elif kind == "pen":
        d.rectangle([x0, y0, x1, y1], fill=(238, 244, 250))
        d.rounded_rectangle([cx - 44, cy - 9, cx + 30, cy + 9], 8, fill=(70, 130, 200), outline=(40, 90, 160), width=2)
        d.rectangle([cx + 30, cy - 6, cx + 44, cy + 6], fill=(200, 200, 200))
        d.line([cx + 44, cy, cx + 54, cy], fill=(120, 120, 120), width=2)
        d.rectangle([cx - 30, cy - 9, cx - 18, cy + 9], fill=(255, 255, 255))
        d.ellipse([x1 - 40, y0 + 10, x1 - 18, y0 + 32], fill=(255, 120, 120), outline=(200, 80, 80), width=2)
        d.line([x1 - 40, y0 + 21, x1 - 18, y0 + 21], fill=(200, 80, 80), width=2)
    elif kind == "heat":
        d.rectangle([x0, y0, x1, y1], fill=(253, 240, 214))
        d.ellipse([x1 - 52, y0 + 6, x1 - 12, y0 + 46], fill=(255, 170, 40), outline=(240, 130, 20), width=2)
        d.rounded_rectangle([cx - 7, cy - 24, cx + 7, cy + 16], 6, fill=WHITE, outline=(150, 150, 150), width=2)
        d.rectangle([cx - 4, cy - 8, cx + 4, cy + 14], fill=RED)
        d.ellipse([cx - 11, cy + 8, cx + 11, cy + 30], fill=RED)
        for i in range(3):
            d.line([cx + 12, cy - 16 + i * 12, cx + 20, cy - 16 + i * 12], fill=(150, 150, 150), width=2)
        text(cx + 24, cy + 16, "30°", OSW7(15), RED)
    elif kind == "scales":
        d.rectangle([x0, y0, x1, y1], fill=(240, 238, 246))
        d.line([cx, cy - 22, cx, cy + 18], fill=(120, 100, 60), width=3)
        d.line([cx - 34, cy - 18, cx + 34, cy - 18], fill=(120, 100, 60), width=3)
        for s in (-1, 1):
            px = cx + s * 34
            d.line([px, cy - 18, px - 10, cy + 2], fill=(120, 100, 60), width=2)
            d.line([px, cy - 18, px + 10, cy + 2], fill=(120, 100, 60), width=2)
            d.arc([px - 13, cy - 2, px + 13, cy + 12], 0, 180, fill=(180, 150, 80), width=3)
        d.polygon([(cx - 16, cy + 24), (cx + 16, cy + 24), (cx + 8, cy + 16), (cx - 8, cy + 16)], fill=(120, 100, 60))
    elif kind == "flag":
        d.rectangle([x0, y0, x1, y1], fill=(224, 240, 248))
        d.polygon([(x0 + 8, y1 - 6), (x0 + 60, y1 - 26), (x0 + 110, y1 - 6)], fill=(110, 160, 110))
        d.line([cx - 20, y1 - 14, cx - 20, y0 + 8], fill=(90, 90, 90), width=3)
        d.polygon([(cx - 20, y0 + 8), (cx + 26, y0 + 15), (cx - 20, y0 + 24)], fill=(20, 120, 70))
        d.ellipse([cx - 12, y0 + 12, cx - 2, y0 + 22], fill=(255, 214, 90))
        d.ellipse([x1 - 44, y0 + 8, x1 - 20, y0 + 32], fill=(255, 214, 90))
    elif kind == "music":
        d.rectangle([x0, y0, x1, y1], fill=(246, 236, 248))
        for i, h in enumerate([14, 22, 30, 40]):
            bx = x0 + 18 + i * 26
            d.rectangle([bx, y1 - 10 - h, bx + 16, y1 - 10], fill=(150, 90, 180))
        d.ellipse([cx + 22, cy + 2, cx + 38, cy + 14], fill=(110, 50, 150))
        d.rectangle([cx + 34, cy - 22, cx + 38, cy + 8], fill=(110, 50, 150))
        d.polygon([(cx + 34, cy - 22), (cx + 48, cy - 16), (cx + 38, cy - 12)], fill=(110, 50, 150))
        d.ellipse([x0 + 14, y0 + 8, x0 + 36, y0 + 30], fill=(255, 214, 90), outline=(200, 150, 40), width=2)
        text(x0 + 25, y0 + 19, "5", INT8(13), (140, 100, 10), anchor="mm")
    elif kind == "coin":
        d.rectangle([x0, y0, x1, y1], fill=(238, 246, 240))
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(255, 196, 40), outline=(200, 150, 40), width=3)
        text(cx, cy, "$", INT8(20), (140, 100, 10), anchor="mm")
        d.polygon([(cx + 22, cy - 16), (cx + 38, cy - 10), (cx + 38, cy + 6), (cx + 22, cy + 14), (cx + 14, cy + 6), (cx + 14, cy - 10)], fill=TEAL)
        d.line([cx + 20, cy - 2, cx + 25, cy + 4], fill=WHITE, width=3)
        d.line([cx + 25, cy + 4, cx + 33, cy - 6], fill=WHITE, width=3)
    elif kind == "fish":
        d.rectangle([x0, y0, x1, y1], fill=(214, 236, 248))
        d.ellipse([cx - 38, cy - 12, cx + 22, cy + 12], fill=(90, 150, 190), outline=(50, 100, 140), width=2)
        d.polygon([(cx + 20, cy), (cx + 42, cy - 14), (cx + 42, cy + 14)], fill=(70, 130, 170))
        d.ellipse([cx - 30, cy - 4, cx - 24, cy + 2], fill=(20, 40, 60))
        d.arc([cx - 22, cy - 10, cx - 8, cy + 10], 270, 90, fill=(50, 100, 140), width=2)
        for i in range(3):
            d.arc([x0 + 10 + i * 8, y0 + 8, x0 + 30 + i * 8, y0 + 24], 0, 180, fill=(150, 200, 230), width=2)

# ---------------------------------------------------------------- hero zone
HZ = 116
# hero card
hx0, hy0, hx1, hy1 = 14, HZ, 560, 388
card(hx0, hy0, hx1, hy1, RED)
scene_train(hx0 + 8, hy0 + 10, hx1 - 8, hy0 + 104)
pin_num(hx0 + 24, hy0 + 26, 1)
d.rounded_rectangle([hx1 - 150, hy0 + 16, hx1 - 16, hy0 + 34], 3, fill=RED)
text(hx1 - 83, hy0 + 25, "FIRST VISIT SINCE 1982", INT8(9), WHITE, anchor="mm")
y = hy0 + 112
text(hx0 + 12, y, "NORTH KOREA · CHINA — DIPLOMACY", INT8(11), RED); y += 16
y = para(hx0 + 12, y, "Kim Jong Un heads home after first state visit since 1982", OSW7(25), hx1 - hx0 - 24, 28, INK, 2); y += 3
y = para(hx0 + 12, y, "Kim's train left Tianjin on Wednesday night after lunch and tea with Xi Jinping. KCNA reported the Tianjin leg on Thursday morning; the Dandong–Sinuiju crossing was expected later in the day.", INT4(11.5), hx1 - hx0 - 24, 15, (50, 55, 65), 3); y += 4
text(hx0 + 12, y, "WHY IT MATTERS  ", INT8(10), RED)
para(hx0 + 12 + d.textlength("WHY IT MATTERS  ", font=INT8(10)), y, "Beijing–Pyongyang ties tighten; Seoul still rejects the North's nuclear status.", INT6(10.5), hx1 - hx0 - 130, 13, INK, 2)
text(hx0 + 12, hy1 - 20, "YONHAP · KCNA — 08:37 KST", INT6(9.5), MUTE)
badge(hx1 - 96, hy1 - 22, "CONFIRMED", GREEN)

# lead cards right
lx0, lx1 = 568, 1010
def lead_card(y0, y1, n, scene, tag, tagcol, kicker, head, deck, why, src, bdg, bcol):
    card(lx0, y0, lx1, y1, tagcol)
    scene(lx0 + 8, y0 + 9, lx1 - 8, y0 + 49)
    pin_num(lx0 + 24, y0 + 24, n)
    tw = d.textlength(tag, font=INT8(9)) + 12
    d.rounded_rectangle([lx1 - 16 - tw, y0 + 15, lx1 - 16, y0 + 33], 3, fill=tagcol)
    text(lx1 - 16 - tw / 2, y0 + 24, tag, INT8(9), WHITE, anchor="mm")
    y = y0 + 53
    text(lx0 + 12, y, kicker, INT8(10), tagcol); y += 14
    y = para(lx0 + 12, y, head, OSW7(17), lx1 - lx0 - 24, 19, INK, 1); y += 2
    y = para(lx0 + 12, y, deck, INT4(10), lx1 - lx0 - 24, 12.5, (50, 55, 65), 3); y += 2
    text(lx0 + 12, y1 - 17, src, INT6(9), MUTE)
    badge(lx1 - 16 - (d.textlength(bdg, font=INT8(9)) + 10), y1 - 19, bdg, bcol)

lead_card(HZ, 250, 2, scene_riyadh, "02:00 AST", RED, "SAUDI ARABIA — MIDDLE EAST WAR",
          "Houthi cruise missile intercepted over Riyadh",
          "Explosions heard shortly before 02:00; debris fell on an Olaya office tower. No casualties. The capital is now in range of the Red Sea war.",
          "", "REUTERS", "REPORTED", AMBER)
lead_card(256, 388, 3, scene_parliament, "177–65", TEAL, "INDIA — PARLIAMENT",
          "Parliament passes bigger House, women's quota",
          "Rajya Sabha clears the package 177–65 after 16 hours of debate; the Lok Sabha ceiling rises 550→850 with a third of seats for women from 2029. States must still ratify.",
          "", "ANI · HINDU BUSINESSLINE — 15:28 IST", "CONFIRMED", GREEN)

# ---------------------------------------------------------------- stat band
sy0, sy1 = 394, 432
d.rounded_rectangle([14, sy0, 1010, sy1], 6, fill=NAVY)
stats = [("44 YRS", "since last NK state visit"), ("177–65", "Rajya Sabha vote"),
         ("104.9", "dollar index · 21-mo high"), ("$449.3B", "Korea reserves · 4.5-yr high"),
         ("02:00", "AST Riyadh intercept"), ("30°C", "Sydney before 09:00")]
sw = (1010 - 14) / 6
for i, (v, s) in enumerate(stats):
    x = 14 + i * sw
    if i: d.line([x, sy0 + 7, x, sy1 - 7], fill=(60, 80, 115), width=1)
    text(x + sw / 2, sy0 + 5, v, OSW7(16), GOLD, anchor="ma")
    text(x + sw / 2, sy0 + 24, s, INT6(8), (190, 205, 228), anchor="ma")

# ---------------------------------------------------------------- mini cards
cards = [
    (4, "gavel", "S. KOREA · THU 11:15 KST", RED, "Ex-first lady Kim Keon Hee's 5-year term made final",
     "Supreme Court upholds the sentence for luxury gifts traded for favours; with an earlier 4 years she faces 9 in all.", "REUTERS · YONHAP", "CONFIRMED", GREEN),
    (5, "chart", "GLOBAL · MARKETS", RCOL["GLOBAL"], "Dollar hits 21-month high as Fed hike bets build",
     "Index 104.9; euro weakest since Apr 2025 at $1.0832, yen touched 161.47. Markets price a 25bp rise next week.", "REUTERS", "CONFIRMED", GREEN),
    (6, "trophy", "AFRICA · LAGOS", GREEN, "Hakimi keeps African crown; Chawinga wins first",
     "Morocco's Hakimi is the first back-to-back winner since Salah; Malawi's Chawinga takes the women's award.", "DAILY EXPRESS · CAF", "CONFIRMED", GREEN),
    (7, "pen", "UK · HEALTH", RCOL["EUROPE"], "Wegovy backed for serious fatty liver disease",
     "NICE recommends weekly doses for MASH; a trial cleared liver inflammation in 62.9% vs 34.3% on placebo.", "REUTERS · NICE", "OFFICIAL", TEAL),
    (8, "heat", "AUSTRALIA · SYDNEY", RCOL["OCEANIA"], "Sydney passes 30°C before 9am; fire bans in force",
     "Total fire bans in the Central West and Riverina as the heatwave builds; Friday tipped to reach 37°C.", "SMH · BOM", "CONFIRMED", GREEN),
    (9, "scales", "PHILIPPINES · MANILA", TEAL, "Duterte impeachment trial reaches day 48",
     "Cross-examination of bank records resumes in the Senate trial; Sara Duterte is due to testify on Friday.", "ABS-CBN NEWS", "REPORTED", AMBER),
    (10, "flag", "BOUGAINVILLE · PACIFIC", RCOL["PACIFIC"], "Bougainville vows to press on for independence",
     "President Toroama answers PNG parliament's rejection: the 97.7% referendum mandate 'still lives'.", "PINA", "CONFIRMED", GREEN),
    (11, "music", "S. KOREA · MUSIC", RED, "BTS No. 5 in Spotify's global 2026 ranking",
     "Album 'Arirang' is No. 2 worldwide and 'Swim' the No. 5 song; Bad Bunny tops the list a fifth time.", "YONHAP · SPOTIFY", "OFFICIAL", TEAL),
    (12, "coin", "CRYPTO · ABU DHABI", AMBER, "Binance recovers $28m from N. Korea-linked hack",
     "Court-frozen USD1 tokens returned — the first recovery from October's $6.3bn theft blamed on TraderTraitor.", "AJU PRESS", "REPORTED", AMBER),
    (13, "fish", "PACIFIC · PORT VILA", RCOL["PACIFIC"], "South Pacific albacore cap set at 56,096 tonnes",
     "WCPFC fixes the 2027–29 limit; how to split it between coastal and fishing nations is unresolved.", "PINA", "CONFIRMED", GREEN),
]
cw2 = (996 - 4 * 9) / 5
for idx, (n, kind, kicker, kcol, head, deck, src, bdg, bcol) in enumerate(cards):
    row, col = divmod(idx, 5)
    x0 = 14 + col * (cw2 + 9); y0 = 438 + row * 164
    x1, y1 = x0 + cw2, y0 + 158
    card(x0, y0, x1, y1, kcol)
    mini_scene(kind, x0 + 6, y0 + 8, x1 - 6, y0 + 54)
    pin_num(x0 + 18, y0 + 20, n, 10)
    y = y0 + 58
    text(x0 + 8, y, kicker, INT8(8.5), kcol); y += 12
    y = para(x0 + 8, y, head, OSW6(13.5), cw2 - 16, 15, INK, 3); y += 1
    y = para(x0 + 8, y, deck, INT4(9.3), cw2 - 16, 11.5, (60, 66, 78), 4)
    text(x0 + 8, y1 - 16, src, INT6(7.8), MUTE)
    badge(x1 - 8 - (d.textlength(bdg, font=INT8(9)) + 10), y1 - 18, bdg, bcol)

# ---------------------------------------------------------------- map
mx0, my0, mx1, my1 = 14, 768, 446, 966
d.rounded_rectangle([mx0, my0, mx1, my1], 6, fill=SKY, outline=(180, 195, 210), width=1)
text(mx0 + 10, my0 + 6, "WHERE IT HAPPENED — PINS ARE STORIES 1–13", OSW6(11), NAVY)
mapbox = (mx0 + 8, my0 + 26, mx1 - 8, my1 - 8)
def proj(lon, lat):
    x = mapbox[0] + (lon + 170) / 360 * (mapbox[2] - mapbox[0])
    y = mapbox[1] + (78 - lat) / 132 * (mapbox[3] - mapbox[1])
    return x, y
for lon in range(-150, 181, 30):
    x, _ = proj(lon, 0); d.line([x, mapbox[1], x, mapbox[3]], fill=(200, 220, 235), width=1)
for lat in range(-30, 76, 30):
    _, y = proj(0, lat); d.line([mapbox[0], y, mapbox[2], y], fill=(200, 220, 235), width=1)
geo = json.load(open(GEO))
def draw_ring(ring):
    pts = [proj(lon, lat) for lon, lat in ring]
    if len(pts) > 2:
        d.polygon(pts, fill=LAND, outline=LAND2)
for f in geo["features"]:
    g = f["geometry"]
    if g["type"] == "Polygon":
        for ring in g["coordinates"]: draw_ring(ring)
    elif g["type"] == "MultiPolygon":
        for poly in g["coordinates"]:
            for ring in poly: draw_ring(ring)
pins = {1: (124.4, 40.1), 2: (46.7, 24.6), 3: (77.2, 28.6), 4: (127.0, 37.6),
        5: (-74.0, 40.7), 6: (3.4, 6.5), 7: (-0.1, 51.5), 8: (151.2, -33.9),
        9: (121.0, 14.6), 10: (155.6, -6.2), 11: (129.1, 35.2), 12: (54.4, 24.4),
        13: (168.3, -17.7)}
offsets = {1: (10, -10), 4: (12, -8), 9: (-14, 8), 11: (14, 10), 12: (-14, -10), 2: (-14, 10), 3: (12, 8)}
for n, (lon, lat) in pins.items():
    x, y = proj(lon, lat)
    ox, oy = offsets.get(n, (0, 0))
    if ox or oy:
        d.line([x, y, x + ox, y + oy], fill=RED, width=1)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=RED)
    pin_num(x + ox, y + oy, n, 8)

# ---------------------------------------------------------------- also strip
ax0, ay0 = 456, 768
text(ax0, ay0, "ALSO ON THURSDAY 3 DECEMBER", OSW6(13), NAVY)
text(1010, ay0 + 2, "20 MORE", INT8(9), MUTE, anchor="ra")
also_cols = [
    [("EAST ASIA", ["Japan services PMI slips to 50.9, six-month low", "Nikkei opens +0.3% at 60,833, banks lead",
                    "S. Korea reserves $449.3bn, 4½-year high", "S. Korea crypto-reporting law takes effect",
                    "Seoul marks first National Sovereignty Day"]),
     ("SE ASIA", ["Thai exporters risk $190m–$3.6bn from US tariffs", "Malaysia weighs death-penalty moratorium vote",
                  "191 groups hail UN keeping Myanmar envoy"]),
     ("SOUTH ASIA", ["FarMart raises $35m Series C for farm AI"]),
     ("CENTRAL ASIA", ["Kyrgyzstan: women outnumber men, 3.74m to 3.66m"])],
    [("EUROPE", ["UK petrol falls 16p — biggest drop since 2000", "UK universities face £1.4bn hole as students fall"]),
     ("N. AMERICA", ["House Democrats put stock-trading ban first"]),
     ("OCEANIA", ["Australia power bills +20% by 2036 if transition slows", "ASIC warns AI voice bots trap super savers",
                  "BluebottleWatch forecasts stings at 254 beaches", "Man charged over Sydney boxing-coach murder",
                  "85% of NZ Christmas ham is imported pork", "White Ferns name squad; Kerr to captain"]),
     ("PACIFIC", ["Pacific tuna control at risk from high-seas transfers"])],
]
for ci, col in enumerate(also_cols):
    x = ax0 + ci * 282
    y = ay0 + 19
    for region, stories in col:
        d.rectangle([x, y + 1, x + 7, y + 9], fill=RCOL[region])
        text(x + 11, y, region, INT8(9), RCOL[region])
        y += 12
        for s in stories:
            text(x + 11, y, "·", INT8(9), MUTE)
            y = para(x + 19, y, s, INT4(9.2), 254, 10.5, INK, 2)
            y += 1.5

# ---------------------------------------------------------------- footer
fy = 970
d.line([14, fy, 1010, fy], fill=(205, 198, 182), width=1)
para(14, fy + 4, "NOT TODAY: Buffett died Tue 1 Dec · Kyiv toll first reported Wed 2 Dec · UN Lebanon report 1 Dec — none counted above. Every story above was first reported on Thu 3 Dec 2026 in its source's time zone. Drawn scenes, not photos.",
     INT6(8.8), 996, 11, (70, 60, 40), 2)
para(14, fy + 27, "Sources: Yonhap, KCNA, Reuters, ANI, Hindu BusinessLine, ABS-CBN, PINA, NICE, SMH, BOM, Aju Press, Bangkok Post, Scoop, Inc42, Qazinform, Guardian, ABS, ICC, Spotify Wrapped.",
     INT4(8.2), 996, 10.5, MUTE, 1)

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
