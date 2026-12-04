#!/usr/bin/env python3
"""Paint entry.png for the make.fun news-image-20261204 bounty.

Original art drawn with PIL by the build agent in-session.
10 verified stories, all from Friday 4 December 2026.
Layout: masthead, UTC timeline, 6 featured cards with small drawings,
world map with numbered dots, ALSO TODAY list, DATE CHECK box.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------- palette ----------
PAPER = (247, 243, 234)
NAVY = (20, 33, 61)
NAVY2 = (27, 45, 84)
GOLD = (212, 175, 55)
INK = (24, 24, 24)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
CARD_EDGE = (205, 198, 182)
TIMELINE_BG = (226, 232, 240)
OCEAN = (214, 230, 242)
LAND = (168, 190, 158)
MAP_EDGE = (120, 145, 120)
DATE_BG = (255, 243, 224)
DATE_EDGE = (214, 150, 60)

# region colours
EU = (52, 110, 190)      # Europe - blue
ME = (214, 110, 40)      # Middle East - orange
NA = (46, 140, 90)       # North America - green
SA = (128, 84, 170)      # South Asia - purple

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


# ================= MASTHEAD =================
d.rectangle([0, 0, W, 108], fill=NAVY)
d.rectangle([0, 108, W, 112], fill=GOLD)
text(512, 10, "THE WORLD IN ONE DAY", font(BOLD, 15), fill=GOLD, anchor="ma")
text(512, 30, "FRIDAY 4 DECEMBER 2026", font(BOLD, 44), fill=(255, 255, 255), anchor="ma")
text(512, 82, "10 STORIES  ·  4 REGIONS  ·  EVERY ONE FROM THIS FRIDAY",
     font(BOLD, 16), fill=GOLD, anchor="ma")

# ================= TIMELINE =================
d.rectangle([0, 112, W, 162], fill=TIMELINE_BG)
text(14, 118, "THE DAY IN UTC", font(BOLD, 13), fill=NAVY)
timeline = [
    ("02:30", "Ladakh polls"),
    ("04:30", "RBI decision"),
    ("~08:00", "Kyiv mourns"),
    ("13:30", "US jobs data"),
    ("14:00", "Chess Game 9"),
    ("~19:45", "Bologna-Roma"),
]
tx = 14
for t, label in timeline:
    text(tx, 138, t, font(BOLD, 13), fill=NAVY)
    text(tx, 138, "", font(REG, 12))
    lw = font(BOLD, 13).getlength(t)
    d.text((tx + lw + 5, 139), label, font=font(REG, 12), fill=INK)
    tx += int(lw) + 5 + int(font(REG, 12).getlength(label)) + 16

# ================= FEATURED CARDS =================
stories = [
    # num, region colour, headline, body, source, draw key
    (1, EU, "KYIV MOURNS ITS DEAD",
     "Kyiv marks a Day of Mourning for 13 people killed in Russian strikes on Dec 2-3. Flags at half-mast; entertainment banned.",
     "Kyiv Independent", "kyiv"),
    (2, ME, "GAZA STORM FLOODS TENTS",
     "Winter rain floods 22,500 tents on a second day. Nasser Hospital wards shut by floodwater; families sleep soaked.",
     "Arab News", "gaza"),
    (3, NA, "HASAN: COURT DECIDES",
     "US Supreme Court weighs a last appeal. Firing-squad execution set for Sat Dec 5, 1pm CT - first US military execution since 1961.",
     "USA Today", "court"),
    (4, EU, "CHESS: GAME 9 TODAY",
     "Sindarov leads champion Gukesh 5-3 in Geneva. Game 9 starts 15:00 CET; Gukesh must win to keep his title alive.",
     "Chess.com", "chess"),
    (5, SA, "LADAKH VOTES TODAY",
     "First polls for all 8 hill councils: 95 seats, 266 candidates, paper ballots. Counting on Dec 6.",
     "PTI", "vote"),
    (6, SA, "RBI DECIDES TODAY",
     "India's central bank announces its rate decision at 10:00 IST. Markets braced for a hike after three days of falls.",
     "Business Standard", "bank"),
]

CARD_W, CARD_H = 498, 128
GX, GY = 12, 170
GAP = 8


def num_badge(x, y, n, color):
    d.ellipse([x, y, x + 26, y + 26], fill=color)
    d.text((x + 13, y + 13), str(n), font=font(BOLD, 15),
           fill=(255, 255, 255), anchor="mm")


def draw_kyiv(x, y, s=1.0):
    # flag pole, blue-yellow flag at half-mast, candle
    d.line([x + 18, y + 8, x + 18, y + 92], fill=(60, 60, 60), width=4)
    d.polygon([(x + 18, y + 14), (x + 66, y + 14), (x + 66, y + 34), (x + 18, y + 34)],
              fill=(0, 91, 187))
    d.polygon([(x + 18, y + 34), (x + 66, y + 34), (x + 66, y + 54), (x + 18, y + 54)],
              fill=(255, 213, 0))
    d.rectangle([x + 76, y + 66, x + 84, y + 92], fill=(230, 230, 220))
    d.ellipse([x + 77, y + 56, x + 83, y + 68], fill=(255, 170, 0))


def draw_gaza(x, y, s=1.0):
    # tent + rain + puddle
    d.polygon([(x + 8, y + 88), (x + 48, y + 30), (x + 88, y + 88)], fill=(200, 150, 90))
    d.polygon([(x + 8, y + 88), (x + 48, y + 30), (x + 48, y + 88)], fill=(170, 120, 70))
    d.polygon([(x + 40, y + 88), (x + 48, y + 66), (x + 56, y + 88)], fill=(60, 45, 35))
    for rx in (x + 14, x + 34, x + 62, x + 82):
        d.line([rx, y + 6, rx - 5, y + 22], fill=(80, 140, 200), width=3)
    d.ellipse([x + 2, y + 86, x + 94, y + 96], fill=(120, 170, 220))


def draw_court(x, y, s=1.0):
    # scales of justice
    d.line([x + 48, y + 12, x + 48, y + 84], fill=(90, 70, 40), width=5)
    d.line([x + 14, y + 22, x + 82, y + 22], fill=(90, 70, 40), width=4)
    d.line([x + 14, y + 22, x + 14, y + 40], fill=(90, 70, 40), width=3)
    d.line([x + 82, y + 22, x + 82, y + 40], fill=(90, 70, 40), width=3)
    d.polygon([(x + 2, y + 40), (x + 26, y + 40), (x + 14, y + 52)], fill=(212, 175, 55))
    d.polygon([(x + 70, y + 40), (x + 94, y + 40), (x + 82, y + 52)], fill=(212, 175, 55))
    d.rectangle([x + 34, y + 84, x + 62, y + 92], fill=(90, 70, 40))


def draw_chess(x, y, s=1.0):
    # 4x4 board + king
    for r in range(4):
        for c in range(4):
            col = (240, 235, 220) if (r + c) % 2 == 0 else (70, 70, 70)
            d.rectangle([x + 8 + c * 20, y + 8 + r * 20,
                         x + 28 + c * 20, y + 28 + r * 20], fill=col)
    d.ellipse([x + 58, y + 52, x + 88, y + 82], fill=(255, 255, 255),
              outline=(40, 40, 40), width=3)
    d.line([x + 73, y + 38, x + 73, y + 54], fill=(40, 40, 40), width=4)
    d.line([x + 65, y + 46, x + 81, y + 46], fill=(40, 40, 40), width=4)


def draw_vote(x, y, s=1.0):
    # mountain + ballot box
    d.polygon([(x + 4, y + 88), (x + 34, y + 30), (x + 64, y + 88)], fill=(90, 120, 160))
    d.polygon([(x + 24, y + 48), (x + 34, y + 30), (x + 44, y + 48), (x + 38, y + 44),
               (x + 30, y + 44)], fill=(255, 255, 255))
    d.rectangle([x + 56, y + 56, x + 92, y + 92], fill=(180, 60, 50))
    d.rectangle([x + 66, y + 56, x + 82, y + 62], fill=(247, 243, 234))
    d.rectangle([x + 60, y + 40, x + 88, y + 56], fill=(255, 255, 255),
                outline=(40, 40, 40), width=2)
    d.text((x + 74, y + 48), "✓", font=font(BOLD, 12), fill=(46, 140, 90), anchor="mm")


def draw_bank(x, y, s=1.0):
    # bank building with columns
    d.polygon([(x + 8, y + 34), (x + 48, y + 10), (x + 88, y + 34)], fill=(150, 120, 70))
    for cx in (x + 18, x + 38, x + 58, x + 78):
        d.rectangle([cx - 4, y + 38, cx + 4, y + 78], fill=(220, 215, 200),
                    outline=(120, 100, 60), width=1)
    d.rectangle([x + 8, y + 78, x + 88, y + 84], fill=(150, 120, 70))
    d.rectangle([x + 4, y + 84, x + 92, y + 92], fill=(120, 95, 55))


DRAW = {"kyiv": draw_kyiv, "gaza": draw_gaza, "court": draw_court,
        "chess": draw_chess, "vote": draw_vote, "bank": draw_bank}

for i, (n, color, head, body, src, key) in enumerate(stories):
    cx = GX + (i % 2) * (CARD_W + GAP)
    cy = GY + (i // 2) * (CARD_H + GAP)
    d.rectangle([cx, cy, cx + CARD_W, cy + CARD_H], fill=CARD, outline=CARD_EDGE, width=2)
    d.rectangle([cx, cy, cx + 6, cy + CARD_H], fill=color)
    num_badge(cx + 16, cy + 12, n, color)
    DRAW[key](cx + 12, cy + 22)
    tx0 = cx + 118
    hl = wrap(head, font(BOLD, 16), CARD_W - 130)
    text(tx0, cy + 10, hl[0], font(BOLD, 16), fill=NAVY)
    by = cy + 34
    for ln in wrap(body, font(REG, 12), CARD_W - 130)[:3]:
        text(tx0, by, ln, font(REG, 12))
        by += 16
    sw = font(BOLD, 11).getlength(src)
    d.text((cx + CARD_W - 10 - sw, cy + CARD_H - 20), src,
           font=font(BOLD, 11), fill=color)

# ================= WORLD MAP =================
MY0, MY1 = 566, 798
d.rectangle([0, MY0, W, MY1], fill=(255, 255, 255), outline=CARD_EDGE, width=2)
text(14, MY0 + 8, "WHERE IT HAPPENED  —  numbered dots match the stories",
     font(BOLD, 14), fill=NAVY)
# legend
legend = [("Europe", EU), ("Middle East", ME), ("N. America", NA), ("S. Asia", SA)]
lx = 620
for name, col in legend:
    d.ellipse([lx, MY0 + 10, lx + 12, MY0 + 22], fill=col)
    d.text((lx + 16, MY0 + 9), name, font=font(REG, 12), fill=INK)
    lx += 16 + int(font(REG, 12).getlength(name)) + 18

MAP_X0, MAP_X1 = 30, 994
MAP_Y0, MAP_Y1 = MY0 + 34, MY1 - 8


def ll2xy(lon, lat):
    x = MAP_X0 + (lon + 170) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (78 - lat) / 138.0 * (MAP_Y1 - MAP_Y0)
    return (x, y)


def poly(points, fill=LAND):
    d.polygon([ll2xy(lo, la) for lo, la in points], fill=fill, outline=MAP_EDGE)


# North America
poly([(-168, 66), (-140, 70), (-125, 71), (-110, 72), (-95, 80), (-85, 79),
      (-78, 72), (-70, 68), (-65, 60), (-56, 52), (-60, 46), (-68, 44),
      (-74, 39), (-76, 34), (-81, 31), (-81, 26), (-85, 29), (-89, 21),
      (-95, 18), (-97, 16), (-92, 14), (-86, 12), (-82, 9), (-79, 9),
      (-83, 14), (-90, 14), (-96, 16), (-104, 20), (-109, 23), (-114, 28),
      (-118, 33), (-124, 40), (-124, 48), (-130, 55), (-140, 60), (-152, 58),
      (-162, 58), (-168, 66)])
# South America
poly([(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18),
      (-70, -24), (-70, -32), (-72, -38), (-73, -45), (-69, -52), (-65, -55),
      (-67, -52), (-65, -45), (-61, -39), (-57, -34), (-51, -31), (-47, -27),
      (-41, -22), (-39, -16), (-35, -8), (-35, -5), (-41, -3), (-44, -2),
      (-50, 0), (-53, 5), (-58, 8), (-62, 10), (-68, 11), (-72, 12), (-76, 10),
      (-79, 9)])
# Africa
poly([(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-6, 35), (0, 36), (10, 37),
      (11, 34), (16, 32), (20, 32), (26, 32), (30, 31), (32, 31), (34, 28),
      (37, 22), (39, 18), (43, 12), (48, 11), (51, 12), (44, 4), (41, 0),
      (40, -5), (40, -11), (38, -16), (35, -21), (32, -27), (28, -33),
      (20, -35), (17, -32), (15, -27), (13, -21), (12, -15), (13, -10),
      (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12), (-17, 15)])
# Eurasia
poly([(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-1, 50),
      (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62),
      (11, 64), (14, 66), (18, 69), (25, 71), (31, 70), (36, 68), (42, 68),
      (48, 69), (54, 68), (60, 69), (66, 70), (72, 72), (78, 72), (84, 74),
      (90, 75), (98, 76), (106, 77), (112, 74), (118, 73), (126, 72),
      (134, 72), (142, 72), (150, 70), (158, 69), (164, 66), (170, 66),
      (178, 65), (178, 62), (170, 60), (162, 60), (158, 52), (155, 59),
      (150, 60), (142, 58), (141, 52), (140, 46), (135, 43), (130, 42),
      (128, 38), (126, 35), (122, 31), (120, 27), (118, 25), (112, 21),
      (109, 18), (106, 10), (104, 9), (101, 7), (99, 9), (97, 12), (95, 15),
      (92, 16), (90, 22), (88, 22), (86, 20), (83, 18), (80, 15), (77, 8),
      (76, 10), (74, 13), (73, 18), (72, 20), (70, 22), (67, 25), (62, 25),
      (58, 26), (55, 27), (52, 28), (50, 29), (48, 30), (50, 26), (54, 24),
      (57, 22), (59, 22), (58, 20), (55, 17), (52, 15), (49, 14), (44, 13),
      (43, 12), (40, 15), (38, 18), (35, 20), (33, 25), (30, 29), (28, 30),
      (25, 32), (20, 32), (16, 32), (11, 34), (10, 37), (5, 37), (0, 36),
      (-5, 35), (-10, 36)])
# Australia
poly([(114, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
      (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
      (153, -32), (153, -27), (150, -23), (146, -19), (142, -11), (137, -12),
      (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
      (114, -22)])
# Greenland
poly([(-55, 60), (-45, 60), (-40, 64), (-32, 68), (-25, 70), (-20, 74),
      (-25, 77), (-35, 80), (-50, 80), (-58, 76), (-60, 70), (-55, 60)])

# ocean label
d.text((MAP_X0 + 6, MAP_Y1 - 18), "ATLANTIC", font=font(BOLD, 10), fill=(110, 140, 170))
d.text((MAP_X1 - 90, MAP_Y1 - 18), "PACIFIC", font=font(BOLD, 10), fill=(110, 140, 170))

dots = [
    (1, 30.5, 50.4, EU),    # Kyiv
    (2, 34.5, 31.5, ME),    # Gaza
    (3, -97.8, 31.1, NA),   # Fort Hood, Texas
    (4, 4.5, 47.8, EU),    # Geneva (nudged west so it clears Bologna)
    (5, 77.6, 34.2, SA),    # Leh, Ladakh
    (6, 70.0, 23.0, SA),    # Mumbai (RBI) - spread west so the India dots clear each other
    (7, 84.0, 17.0, SA),    # Chennai (IMD rain) - spread east
    (8, 76.5, 9.0, SA),     # Bengaluru (Flipkart) - spread south
    (9, -77.0, 38.9, NA),   # Washington DC
    (10, 12.8, 43.2, EU),  # Bologna (nudged south-east to clear Geneva)
]
for n, lon, lat, col in dots:
    x, y = ll2xy(lon, lat)
    d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=col, outline=(255, 255, 255), width=2)
    d.text((x, y), str(n), font=font(BOLD, 11), fill=(255, 255, 255), anchor="mm")

# ================= ALSO TODAY =================
AY0 = 806
text(14, AY0, "ALSO TODAY", font(BOLD, 14), fill=NAVY)
also = [
    (7, SA, "INDIA WEATHER — IMD: heavy rain in Tamil Nadu, snow in J&K and Ladakh, fog over Delhi.",
     "Economic Times"),
    (8, SA, "FLIPKART — Krishnamurthy's last day as CEO; Bhagat takes over in Feb 2027.",
     "Walmart"),
    (9, NA, "US JOBS REPORT — November payrolls due today, 08:30 ET; a key test for the Fed.",
     "Business Standard"),
    (10, EU, "BOLOGNA v ROMA — Bologna host Roma tonight in Serie A as the title race tightens.",
     "Serie A"),
]
ay = AY0 + 22
for n, col, line, src in also:
    num_badge(14, ay, n, col)
    d.text((46, ay + 3), line, font=font(REG, 13), fill=INK)
    sw = font(BOLD, 11).getlength(src)
    d.text((1010 - sw, ay + 5), src, font=font(BOLD, 11), fill=col)
    ay += 20

# ================= DATE CHECK =================
DY0 = 906
d.rectangle([12, DY0, 1012, 1008], fill=DATE_BG, outline=DATE_EDGE, width=2)
text(24, DY0 + 6, "DATE CHECK — what we deliberately LEFT OUT (all real news, wrong day)",
     font(BOLD, 13), fill=(140, 70, 10))
checks = [
    "Kyiv mall strike, 4-5 killed  ·  Turkey 5.5 quake in Corum  ·  UN $2.8bn Horn of Africa appeal  ·  all Dec 3",
    "Nobel chief Frydnes denied a 2nd term  ·  Vatican abuse report  ·  Assad aide charged in France  ·  all Dec 3",
    "Rajya Sabha passes women's-reservation bills  ·  CAT answer key out  ·  Gagan Narang IOA chief  ·  all Dec 3",
    "Nvidia's Huang grilled by US Senate  ·  WBBL: Perth beat Brisbane in a Super Over  ·  all Dec 3",
    "Epstein Files Act II passes US Senate  ·  UN Palestine vote 151-8  ·  all Dec 1-2, not today",
]
cy = DY0 + 28
for ln in checks:
    d.text((24, cy), "✕  " + ln, font=font(REG, 12), fill=(90, 50, 10))
    cy += 14

# ================= FOOTER =================
text(512, 1012, "All 10 stories verified from live sources on 4 Dec 2026  ·  Drawn by hand, no photos  ·  make.fun bounty",
     font(REG, 10), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png")
