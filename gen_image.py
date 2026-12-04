#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Original flat illustration, drawn entirely with Pillow primitives:
no photos, no copied art, no network. Deterministic: same bytes
every run.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_S = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_center(d, cx, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)
    return y + f.size


def wrap(d, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def panel_text(d, x, y, w, head, sub, head_size=30, sub_size=19, head_fill=(255, 255, 255)):
    f_h, f_s = font(FONT_B, head_size), font(FONT_R, sub_size)
    yy = y
    for ln in wrap(d, head, f_h, w):
        d.text((x, yy), ln, font=f_h, fill=head_fill)
        yy += head_size + 4
    yy += 2
    for ln in wrap(d, sub, f_s, w):
        d.text((x, yy), ln, font=f_s, fill=(235, 235, 235))
        yy += sub_size + 4
    return yy


img = Image.new("RGB", (W, H), (245, 240, 226))
d = ImageDraw.Draw(img)

NAVY = (16, 32, 64)
CREAM = (245, 240, 226)
RED = (178, 34, 34)

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 156], fill=(198, 162, 39))  # gold rule
# auto-fit the date line so it never clips
date_size = 58
while True:
    f_date = font(FONT_S, date_size)
    if d.textlength("THURSDAY, 3 DECEMBER 2026", font=f_date) <= 960 or date_size <= 30:
        break
    date_size -= 2
text_center(d, W // 2, 18, "THURSDAY, 3 DECEMBER 2026", f_date, (255, 255, 255))
text_center(d, W // 2, 96, "THE WORLD IN ONE DAY", font(FONT_B, 30), (198, 162, 39))

# ------------------------------------------------- hero: Strait of Hormuz
HX, HY, HW, HH = 16, 172, 992, 300
# dusk sky bands
for i, col in enumerate([(64, 84, 120), (96, 92, 110), (150, 96, 82), (214, 130, 74)]):
    d.rectangle([HX, HY + i * 52, HX + HW, HY + (i + 1) * 52], fill=col)
# sun low on the horizon
d.ellipse([HX + 800, HY + 118, HX + 880, HY + 198], fill=(255, 196, 90))
# sea
d.rectangle([HX, HY + 208, HX + HW, HY + HH], fill=(24, 58, 92))
for x0 in range(HX, HX + HW, 46):
    d.arc([x0, HY + 232, x0 + 44, HY + 250], 0, 180, fill=(90, 140, 190), width=3)
    d.arc([x0 + 20, HY + 262, x0 + 64, HY + 280], 0, 180, fill=(70, 120, 170), width=3)
# tanker hull
d.polygon([(HX + 90, HY + 168), (HX + 640, HY + 168), (HX + 600, HY + 232),
           (HX + 130, HY + 232)], fill=(122, 28, 28))
d.rectangle([HX + 120, HY + 128, HX + 620, HY + 168], fill=(150, 40, 40))
# containers
for i, col in enumerate([(198, 162, 39), (40, 110, 150), (60, 140, 90), (198, 162, 39)]):
    d.rectangle([HX + 150 + i * 110, HY + 92, HX + 250 + i * 110, HY + 128], fill=col)
# bridge tower
d.rectangle([HX + 620, HY + 84, HX + 672, HY + 168], fill=(235, 235, 235))
for yy in (HY + 96, HY + 116, HY + 136):
    d.rectangle([HX + 628, yy, HX + 664, yy + 12], fill=(16, 32, 64))
# flames from mid-deck, bases sitting on the deck line
for (fx, fy, fs) in [(330, 92, 40), (380, 72, 50), (430, 92, 38)]:
    d.polygon([(HX + fx - fs, HY + 128), (HX + fx, HY + fy - 20),
               (HX + fx + fs, HY + 128)], fill=(255, 140, 0))
    d.polygon([(HX + fx - fs // 2, HY + 128), (HX + fx, HY + fy + 10),
               (HX + fx + fs // 2, HY + 128)], fill=(255, 220, 60))
# smoke plume, kept inside the hero panel
for (sx, sy, sr) in [(400, 48, 30), (440, 26, 38), (490, 48, 30), (360, 30, 26)]:
    d.ellipse([HX + sx - sr, HY + sy - sr, HX + sx + sr, HY + sy + sr], fill=(70, 70, 70))
# sea mine with spikes, floating at the waterline right of the hull
mx, my = HX + 830, HY + 220
d.ellipse([mx - 17, my - 17, mx + 17, my + 17], fill=(20, 20, 20))
for ang in range(0, 360, 45):
    a = math.radians(ang)
    d.line([mx + 15 * math.cos(a), my + 15 * math.sin(a),
            mx + 27 * math.cos(a), my + 27 * math.sin(a)], fill=(20, 20, 20), width=5)
d.arc([mx - 36, my - 8, mx - 12, my + 16], 200, 340, fill=(200, 220, 240), width=3)
d.arc([mx + 12, my - 8, mx + 36, my + 16], 200, 340, fill=(200, 220, 240), width=3)
# hero caption bar
d.rectangle([HX, HY + HH - 64, HX + HW, HY + HH], fill=(10, 20, 40))
panel_text(d, HX + 20, HY + HH - 58, HW - 40,
           "TANKER BURNS AFTER MINE STRIKE",
           "Strait of Hormuz: an oil tanker hits a mine and catches fire, Iran's Revolutionary Guard says.",
           head_size=30, sub_size=19)

# ------------------------------------------------------------ four panels
PX, PY = 16, 488
PW, PH = 488, 218
GAP = 16

panels = [
    # (bg, accent, headline, sub, scene)
    ((52, 74, 110), (255, 196, 90), "KYIV MALL HIT",
     "Russian strike on a shopping centre in Obolon kills at least 4.",
     "mall"),
    ((16, 64, 64), (198, 162, 39), "HUANG: CHIPS SMUGGLED",
     "Nvidia chief tells the U.S. Senate chips are reaching China.",
     "senate"),
    ((24, 32, 56), (120, 200, 120), "BITCOIN SINKS 12%",
     "Two-year low near $53,000 after the NSA's encryption warning.",
     "chart"),
    ((90, 60, 40), (140, 190, 220), "GAZA TENTS FLOODED",
     "Winter storm swamps more than 20,000 shelters in Gaza.",
     "tents"),
]

for i, (bg, acc, head, sub, scene) in enumerate(panels):
    x = PX + (i % 2) * (PW + GAP)
    y = PY + (i // 2) * (PH + GAP)
    d.rectangle([x, y, x + PW, y + PH], fill=bg)
    d.rectangle([x, y, x + PW, y + 8], fill=acc)
    # ---- scene strip (top 96 px of panel)
    sy = y + 16
    if scene == "mall":
        d.rectangle([x + 30, sy + 34, x + 200, sy + 96], fill=(200, 200, 200))
        d.rectangle([x + 30, sy + 34, x + 200, sy + 52], fill=(150, 40, 40))
        for wx in range(x + 44, x + 196, 26):
            d.rectangle([wx, sy + 60, wx + 16, sy + 78], fill=(255, 220, 60))
        for (fx, fy, fs) in [(120, 20, 26), (150, 6, 32), (180, 20, 24)]:
            d.polygon([(x + fx - fs, sy + 46), (x + fx, sy + 46 - fs),
                       (x + fx + fs, sy + 46)], fill=(255, 140, 0))
        for (sx2, sy2, sr) in [(130, 16, 14), (160, 10, 18)]:
            d.ellipse([x + sx2 - sr, sy + sy2 - sr, x + sx2 + sr, sy + sy2 + sr],
                      fill=(120, 120, 120))
        d.rectangle([x + 220, sy + 60, x + 460, sy + 96], fill=(40, 56, 84))
        d.text((x + 232, sy + 66), "KYIV", font=font(FONT_B, 26), fill=(255, 255, 255))
    elif scene == "senate":
        # capitol dome
        d.rectangle([x + 60, sy + 56, x + 170, sy + 96], fill=(235, 235, 235))
        d.pieslice([x + 80, sy + 6, x + 150, sy + 62], 180, 360, fill=(235, 235, 235))
        d.rectangle([x + 110, sy - 2, x + 120, sy + 10], fill=(198, 162, 39))
        for cx in range(x + 66, x + 166, 20):
            d.rectangle([cx, sy + 66, cx + 10, sy + 88], fill=(16, 32, 64))
        # witness desk + microphone
        d.rectangle([x + 250, sy + 66, x + 460, sy + 96], fill=(120, 70, 40))
        d.line([x + 330, sy + 66, x + 330, sy + 40], fill=(20, 20, 20), width=4)
        d.ellipse([x + 322, sy + 32, x + 338, sy + 48], fill=(20, 20, 20))
        d.text((x + 252, sy + 10), "WASHINGTON", font=font(FONT_B, 26), fill=(255, 255, 255))
    elif scene == "chart":
        d.rectangle([x + 24, sy + 8, x + 464, sy + 92], fill=(16, 24, 44))
        pts = [(x + 34, sy + 20), (x + 110, sy + 26), (x + 186, sy + 22),
               (x + 262, sy + 48), (x + 338, sy + 66), (x + 414, sy + 84), (x + 452, sy + 88)]
        d.line(pts, fill=(255, 90, 90), width=6, joint="curve")
        d.ellipse([x + 442, sy + 78, x + 462, sy + 98], fill=(255, 90, 90))
        d.text((x + 36, sy + 52), "-12%", font=font(FONT_B, 30), fill=(255, 90, 90))
        d.text((x + 360, sy + 14), "BTC", font=font(FONT_B, 26), fill=(255, 255, 255))
    else:  # tents
        d.rectangle([x + 24, sy + 8, x + 464, sy + 92], fill=(70, 48, 34))
        for tx in (60, 190, 320):
            d.polygon([(x + tx, sy + 88), (x + tx + 55, sy + 30), (x + tx + 110, sy + 88)],
                      fill=(220, 210, 190))
            d.line([x + tx, sy + 88, x + tx + 55, sy + 30], fill=(120, 100, 80), width=3)
            d.line([x + tx + 110, sy + 88, x + tx + 55, sy + 30], fill=(120, 100, 80), width=3)
        d.rectangle([x + 24, sy + 88, x + 464, sy + 96], fill=(60, 120, 180))
        for rx in range(x + 30, x + 460, 34):
            d.line([rx, sy + 10, rx - 8, sy + 30], fill=(140, 190, 220), width=3)
        d.rectangle([x + 322, sy + 6, x + 452, sy + 40], fill=(16, 24, 44))
        d.text((x + 330, sy + 10), "GAZA", font=font(FONT_B, 26), fill=(255, 255, 255))
    # ---- headline + sub below the scene
    panel_text(d, x + 20, y + 122, PW - 40, head, sub, head_size=28, sub_size=18)

# ---------------------------------------------------------------- footer
d.rectangle([0, 952, W, H], fill=NAVY)
d.rectangle([0, 952, W, 958], fill=(198, 162, 39))
text_center(d, W // 2, 972, "HORMUZ  •  KYIV  •  WASHINGTON  •  MARKETS  •  GAZA",
            font(FONT_B, 26), (255, 255, 255))
text_center(d, W // 2, 1000, "Thursday 3 December 2026",
            font(FONT_R, 20), (198, 162, 39))

img.save(OUT, "PNG", optimize=True)
print("saved", OUT)
