#!/usr/bin/env python3
"""Paint entry.png for news-image-20261204 v2: 50 verified Dec 4 stories.

Original art drawn in code with PIL. No photos, no copied images.
Layout (1024x1024): masthead, 6 featured cards, UTC timeline, world map
with 50 numbered dots, a 44-story list, and a DATE CHECK box.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (90, 90, 82)
NAVY = (11, 31, 58)
CARD = (255, 255, 255)
LINE = (200, 192, 175)
OCEAN = (214, 230, 240)
LAND = (196, 208, 186)
LAND_EDGE = (140, 156, 130)
RED = (185, 28, 28)
DATE_BG = (253, 240, 240)

REGION_COLORS = {
    "Europe": (37, 99, 235),
    "North America": (220, 38, 38),
    "Middle East": (217, 119, 6),
    "South Asia": (5, 150, 105),
    "East Asia & Pacific": (124, 58, 237),
    "Africa": (234, 88, 12),
    "South America": (8, 145, 178),
}

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- RBI outcome: the announcement was made 10:00 IST (04:30 UTC), but the
# rate decision itself was not yet indexed by any source at build time, so
# the card states only verified facts and NO rate. Do not guess 25 vs 50 bps.
RBI_HEADLINE = "RBI announces its decision"
RBI_DETAIL = ("Governor Malhotra delivers the rate statement at 10:00 IST; "
              "inflation hit 6.09% in October, above the 6% limit.")

FEATURED = [
    {"n": 1, "region": "Europe",
     "headline": "Kyiv hit again: fresh Russian strikes kill 8",
     "detail": ("Missiles strike the capital on Friday morning; the city also "
                "mourns 13 killed in strikes on Dec 2-3."),
     "source": "Moneycontrol", "lon": 30.5, "lat": 50.4, "off": (-8, -4)},
    {"n": 2, "region": "Middle East",
     "headline": "Gaza storm floods 22,500 tents",
     "detail": ("Winter rain swamps camps for a second day; Nasser Hospital "
                "wards shut by floodwater."),
     "source": "Arab News", "lon": 34.5, "lat": 31.5, "off": (-8, -6)},
    {"n": 3, "region": "South Asia",
     "headline": RBI_HEADLINE,
     "detail": RBI_DETAIL,
     "source": "Business Standard", "lon": 77.2, "lat": 28.6, "off": (-6, 4)},
    {"n": 4, "region": "North America",
     "headline": "Bitcoin near two-year low",
     "detail": ("Hovers near $53,200, a two-year low, after Thursday's ~12% "
                "plunge on a post-quantum alarm."),
     "source": "Bloomberg", "lon": -74.0, "lat": 40.7, "off": (-8, -8)},
    {"n": 5, "region": "North America",
     "headline": "Carney drops Canada's 2030 climate target",
     "detail": ("Target scrapped as Bill C-39 passes the House; Ottawa shifts "
                "to a new climate plan."),
     "source": "BBC", "lon": -75.7, "lat": 45.4, "off": (0, 0)},
    {"n": 6, "region": "Europe",
     "headline": "Chess Game 9: Sindarov leads Gukesh 5-3",
     "detail": ("World title match in Geneva; Game 9 starts 15:00 CET after "
                "the Game 8 draw."),
     "source": "Chess.com", "lon": 6.1, "lat": 46.2, "off": (-8, -4)},
]

# (number, region, headline, source, lon, lat, dx, dy)
LIST = [
    (7, "Europe", "Kyiv Day of Mourning for 13 killed Dec 2-3",
     "Kyiv Independent", 30.5, 50.4, 8, 4),
    (8, "Europe", "Prince Harry loses state-funded security battle",
     "Japan Times", -0.1, 51.5, -8, -4),
    (9, "Europe", "Polish defence chief: NATO lacks air defence",
     "Japan Times", 21.0, 52.2, 0, 0),
    (10, "Europe", "Russia expands rival satellite network vs Starlink",
     "Japan Times", 37.6, 55.8, 0, 0),
    (11, "Europe", "Bologna host Roma tonight in Serie A",
     "Serie A", 11.3, 44.5, 0, 0),
    (12, "Europe", "EU targets 11 members' parties in values dispute",
     "Daily Telegraph NZ", 4.35, 50.85, 0, 0),
    (13, "Europe", "Europe's envoys meet Rubio in Washington today",
     "Axios", -77.0, 38.9, -14, -6),
    (14, "Europe", "Record flu hospitalisations in England for time of year",
     "The Guardian", -0.1, 51.5, 8, 4),
    (15, "North America", "US jobs report due 13:30 UTC, +90K forecast",
     "Reuters", -77.0, 38.9, 0, -10),
    (16, "North America", "Trump issued 63 pardons and commutations",
     "Al Jazeera", -77.0, 38.9, 14, -6),
    (17, "North America", "Warren: Huang lied to Congress, should be prosecuted",
     "TechCrunch", -77.0, 38.9, -8, 8),
    (18, "North America", "DOJ immigration chiefs quit after judge's pressure claim",
     "Sunday Guardian", -77.0, 38.9, 8, 8),
    (19, "North America", "NJ port blocks Russian fuel tankers, governor slams deal",
     "Sunday Guardian", -74.2, 40.5, 8, 6),
    (20, "North America", "260+ animals die in California ranch floods",
     "The Guardian", -121.0, 37.0, 0, 0),
    (21, "North America", "Hasan execution: court decision awaited; firing squad Sat 1pm CT",
     "SCOTUSblog", -94.9, 39.35, 0, 0),
    (22, "North America", "College football: five conference title games tonight",
     "EssentiallySports", -96.8, 32.8, 0, 0),
    (23, "Middle East", "Eisenkot nears new Israel government after defections",
     "Japan Times", 35.2, 31.8, 8, 6),
    (24, "Middle East", "Saudi vows firm response to Houthi attacks",
     "Times of India", 46.7, 24.7, 0, 0),
    (25, "Middle East", "Pakistan PM Sharif visits Iran for ECO summit",
     "Reuters", 51.4, 35.7, 0, 0),
    (26, "Middle East", "Hormuz standoff: Iran vows to break US naval blockade",
     "Reuters", 56.3, 26.6, 0, 0),
    (27, "Middle East", "Oil steadies near $84/$93 as US-Iran tensions rise",
     "Moneycontrol", 55.3, 25.2, 0, 0),
    (28, "South Asia", "Ladakh votes in first hill-council polls: 95 seats, 266 candidates",
     "PTI", 77.6, 34.2, 6, -4),
    (29, "South Asia", "India weather: rain Tamil Nadu, snow J&K/Ladakh, fog Delhi",
     "Economic Times", 80.3, 13.1, 6, -4),
    (30, "South Asia", "Flipkart CEO's last day; Bhagat takes over Feb 2027",
     "Walmart", 77.6, 13.0, -6, 4),
    (31, "South Asia", "Awami League's 13-day protest plan begins in Dhaka",
     "WIO News", 90.4, 23.8, -8, -4),
    (32, "South Asia", "UN tells staff in Bangladesh to limit movements",
     "The Business Standard", 90.4, 23.8, 8, 4),
    (33, "South Asia", "Indian benchmarks muted ahead of RBI decision",
     "Moneycontrol", 72.9, 19.1, 0, 0),
    (34, "East Asia & Pacific", "Japan's crown prince to attend Thai queen mother's funeral",
     "Japan Times", 139.7, 35.7, -12, -4),
    (35, "East Asia & Pacific", "Fukui eyed for Japan-South Korea summit",
     "Japan Times", 136.2, 36.1, 0, 0),
    (36, "East Asia & Pacific", "Japanese households snap up govt bonds as yields rise",
     "Japan Times", 139.7, 35.7, 10, -6),
    (37, "East Asia & Pacific", "Bessent, Katayama discuss markets after yen slide",
     "Japan Times", 139.7, 35.7, 0, 8),
    (38, "East Asia & Pacific", "Asian stocks rise; Kospi +2.6% enters bull market",
     "Bloomberg", 127.0, 37.5, 0, 0),
    (39, "East Asia & Pacific", "Woolworths misled shoppers with fake discounts, court rules",
     "BBC", 151.2, -33.9, 0, 0),
    (40, "East Asia & Pacific", "Five-nation Sama-Sama naval drill wraps up in Subic Bay",
     "updatefoxnews", 120.2, 13.8, 0, 0),
    (41, "Africa", "Google Innovation Centre opens in Soweto",
     "PANA", 28.0, -26.2, 0, 0),
    (42, "Africa", "South Africa host Bangladesh in ODI today",
     "Sportradar", 18.4, -33.9, 0, 0),
    (43, "Africa", "Ghana: can it turn raw commodities into industrial wealth?",
     "Al Jazeera", -0.2, 5.6, 0, 0),
    (44, "Africa", "Delhi Royals win Super 90 opener in Nairobi",
     "Daily Kiran", 36.8, -1.3, -10, -4),
    (45, "Africa", "COMESA's regional AI rules workshop wraps up in Nairobi",
     "Youm7", 36.8, -1.3, 10, -6),
    (46, "Africa", "Billionaires' wealth surges 25% to record high",
     "Citizen Digital", 36.8, -1.3, 0, 8),
    (47, "South America", "Brazil battery capacity auctions in $10bn December programme",
     "BNamericas", -47.9, -15.8, -10, -4),
    (48, "South America", "Brazil's Supreme Court opens Dosimetry Law trial, Dec 4-15",
     "O Globo", -47.9, -15.8, 10, -6),
    (49, "South America", "Rio prosecutors arrest 12 in milicia raid",
     "Brazil Issue", -43.2, -22.9, 0, 0),
    (50, "South America", "Lula begins talks with Centrao leaders on cabinet posts",
     "Brazil Issue", -47.9, -15.8, 0, 8),
]

TIMELINE = [
    ("00:01", "Billionaires' wealth hits record high"),
    ("01:41", "Carney drops Canada's 2030 target"),
    ("02:14", "Fresh Russian strikes kill 8 in Kyiv"),
    ("04:30", "RBI announces its decision"),
    ("~06:00", "Gaza storm floods 22,500 tents, day two"),
    ("13:30", "US jobs report lands"),
    ("14:00", "Chess Game 9 begins"),
    ("19:45", "Bologna v Roma kick off"),
]

DATE_CHECK = [
    "Zuniga jailed 15 years in Bolivia - Dec 3 (BBC)",
    "WMO: El Nino to persist into 2027 - Dec 3 (Reuters)",
    "Kyiv mall strike, 4-5 killed - Dec 3",
    "Turkey 5.5 Corum quake - Dec 3",
    "Epstein Files Act II passes US Senate - Dec 2",
    "Trump signs Affordability and Jobs Act - Dec 3",
]

# Rough continent outlines (lon, lat), drawn equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 35),
     (-80, 25), (-85, 20), (-90, 15), (-95, 16), (-100, 20), (-105, 23),
     (-110, 28), (-115, 32), (-120, 35), (-125, 40), (-125, 49),
     (-135, 58), (-150, 60), (-165, 60)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10),
     (-35, -15), (-40, -25), (-48, -30), (-55, -35), (-60, -40),
     (-65, -45), (-70, -52), (-73, -50), (-73, -40), (-72, -30),
     (-70, -20), (-75, -15), (-80, -5)],
    [(-10, 36), (-5, 40), (-2, 44), (0, 46), (5, 50), (8, 55), (10, 58),
     (15, 60), (20, 65), (25, 70), (30, 70), (35, 68), (40, 65),
     (35, 60), (30, 55), (25, 50), (20, 45), (15, 40), (10, 38),
     (5, 36), (0, 36), (-5, 36)],
    [(-10, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 20), (43, 12), (48, 10), (51, 5), (48, 0), (42, -5),
     (40, -15), (35, -25), (30, -30), (25, -35), (20, -35), (15, -30),
     (12, -20), (10, -10), (8, 0), (5, 5), (0, 5), (-8, 5), (-15, 10),
     (-17, 15), (-15, 25)],
    [(35, 68), (45, 70), (60, 70), (75, 73), (90, 75), (110, 76),
     (130, 72), (150, 70), (170, 67), (180, 65), (170, 60), (160, 55),
     (150, 50), (140, 45), (135, 40), (130, 35), (125, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 20), (85, 20),
     (80, 10), (75, 8), (70, 15), (65, 25), (60, 25), (55, 25),
     (50, 28), (45, 30), (40, 35), (35, 36), (30, 36), (25, 36),
     (30, 40), (35, 45), (40, 50), (45, 55), (40, 60)],
    [(113, -22), (114, -30), (120, -35), (130, -32), (140, -38),
     (150, -37), (153, -27), (150, -22), (145, -15), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

MAP_X0, MAP_X1 = 6, 1018
MAP_LAT_TOP, MAP_LAT_BOT = 75, -55


def project(lon, lat, map_y0, map_h):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = map_y0 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * map_h
    return x, y


def section_header(d, y, text, color=INK):
    d.text((12, y), text, font=font(13, bold=True), fill=color)
    return y + 20


def draw_dot(d, n, region, lon, lat, dx, dy, map_y0, map_h, r=7):
    x, y = project(lon, lat, map_y0, map_h)
    x += dx
    y += dy
    col = REGION_COLORS[region]
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255), width=1)
    fnt = font(7 if n < 10 else 6, bold=True)
    label = str(n)
    tw = fnt.getlength(label)
    d.text((x - tw / 2, y - 5 if n < 10 else y - 4.5), label, font=fnt,
           fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.text((12, 8), "THE WORLD IN ONE IMAGE", font=font(27, bold=True),
           fill=(255, 255, 255))
    d.text((12, 38), "FRIDAY 4 DECEMBER 2026",
           font=font(13, bold=True), fill=(255, 214, 64))
    right = "50 STORIES  ·  7 REGIONS  ·  EVERY ONE FROM THIS FRIDAY"
    d.text((W - 12 - font(12, bold=True).getlength(right), 20), right,
           font=font(12, bold=True), fill=(255, 255, 255))

    # ---- Sub-line -------------------------------------------------------
    d.text((12, 61),
           "Every story below happened, or was first reported, on Friday 4 December 2026.",
           font=font(11), fill=MUTED)

    # ---- Featured cards -------------------------------------------------
    y = 80
    card_w = (W - 24 - 8) // 2
    card_h = 94
    for i, story in enumerate(FEATURED):
        row, col = divmod(i, 2)
        x0 = 12 + col * (card_w + 8)
        y0 = y + row * (card_h + 5)
        colr = REGION_COLORS[story["region"]]
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD,
                    outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + 6, y0 + card_h], fill=colr)
        d.ellipse([x0 + 16, y0 + 12, x0 + 38, y0 + 34], fill=colr)
        num = str(story["n"])
        nf = font(12, bold=True)
        d.text((x0 + 27 - nf.getlength(num) / 2, y0 + 15), num, font=nf,
               fill=(255, 255, 255))
        tag = story["region"].upper()
        tf = font(9, bold=True)
        d.text((x0 + card_w - 8 - tf.getlength(tag), y0 + 10), tag,
               font=tf, fill=colr)
        hl = wrap(story["headline"], font(14, bold=True), card_w - 56)
        hy = y0 + 8
        for line in hl[:2]:
            d.text((x0 + 46, hy), line, font=font(14, bold=True), fill=INK)
            hy += 17
        det = wrap(story["detail"], font(11), card_w - 26)
        dy = y0 + 46
        for line in det[:2]:
            d.text((x0 + 14, dy), line, font=font(11), fill=(60, 60, 60))
            dy += 14
        src = "Source: " + story["source"]
        sf = font(9)
        d.text((x0 + card_w - 8 - sf.getlength(src), y0 + card_h - 15),
               src, font=sf, fill=MUTED)

    # ---- UTC timeline ---------------------------------------------------
    y = section_header(d, 380, "THE DAY IN UTC")
    line_y = y + 16
    d.line([16, line_y, W - 16, line_y], fill=NAVY, width=2)
    slot = (W - 32) / len(TIMELINE)
    for i, (time, label) in enumerate(TIMELINE):
        cx = 16 + slot * (i + 0.5)
        d.ellipse([cx - 5, line_y - 5, cx + 5, line_y + 5], fill=NAVY,
                  outline=(255, 255, 255), width=1)
        tf = font(10, bold=True)
        d.text((cx - tf.getlength(time) / 2, line_y - 16), time, font=tf,
               fill=NAVY)
        lines = wrap(label, font(9), slot - 8)
        ly = line_y + 9
        for line in lines[:3]:
            lf = font(9)
            d.text((cx - lf.getlength(line) / 2, ly), line, font=lf,
                   fill=(60, 60, 60))
            ly += 11

    # ---- World map ------------------------------------------------------
    y = section_header(d, 462, "WHERE IT HAPPENED - EVERY STORY NUMBERED")
    map_y0, map_h = y, 122
    d.rectangle([MAP_X0, map_y0, MAP_X1, map_y0 + map_h], fill=OCEAN,
                outline=LINE, width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_y0, map_h) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for story in FEATURED:
        draw_dot(d, story["n"], story["region"], story["lon"], story["lat"],
                 story["off"][0], story["off"][1], map_y0, map_h)
    for (n, region, _hl, _src, lon, lat, dx, dy) in LIST:
        draw_dot(d, n, region, lon, lat, dx, dy, map_y0, map_h)
    # legend
    lx = 12
    ly = map_y0 + map_h + 6
    for region, colr in REGION_COLORS.items():
        d.rectangle([lx, ly, lx + 9, ly + 9], fill=colr)
        lf = font(9)
        d.text((lx + 12, ly - 1), region, font=lf, fill=(60, 60, 60))
        lx += 12 + lf.getlength(region) + 14

    # ---- 44-story list --------------------------------------------------
    y = section_header(d, 626, "ALSO ON FRIDAY - 44 MORE STORIES")
    col_w = (W - 24 - 16) // 2
    col_x = [12, 12 + col_w + 16]
    # measure both columns, shrink font if the list would overflow.
    # The measured height must match the drawn height exactly:
    # each item takes len(lines) * row_h1 pixels, no extra gap.
    budget = 950 - y
    fsize = 11
    while fsize >= 9:
        lf = font(fsize)
        row_h1 = fsize + 3
        rows = []
        for half in (LIST[:22], LIST[22:]):
            col_rows = []
            for (n, region, hl, src, _lon, _lat, _dx, _dy) in half:
                full = "%d. %s - %s" % (n, hl, src)
                lines = wrap(full, lf, col_w)
                col_rows.append((n, region, lines))
            rows.append(col_rows)
        need = max(sum(len(r[2]) * row_h1 for r in col) for col in rows)
        if need <= budget:
            break
        fsize -= 1
    row_h1 = fsize + 3
    for ci, col_rows in enumerate(rows):
        cy = y
        for (n, region, lines) in col_rows:
            for li, line in enumerate(lines):
                if li == 0:
                    # number in region colour, rest in ink
                    num = "%d. " % n
                    nf = font(fsize, bold=True)
                    d.text((col_x[ci], cy), num, font=nf,
                           fill=REGION_COLORS[region])
                    rest = line[len(num):]
                    d.text((col_x[ci] + nf.getlength(num), cy), rest,
                           font=font(fsize), fill=INK)
                else:
                    d.text((col_x[ci], cy), line, font=font(fsize), fill=INK)
                cy += row_h1

    # ---- DATE CHECK -----------------------------------------------------
    y = 950
    d.rectangle([12, y, W - 12, y + 56], fill=DATE_BG, outline=RED, width=1)
    d.text((20, y + 5), "DATE CHECK - REAL NEWS, WRONG DAY (NOT INCLUDED)",
           font=font(11, bold=True), fill=RED)
    for i, item in enumerate(DATE_CHECK):
        cx = 20 + (i % 2) * 500
        cy = y + 24 + (i // 2) * 10
        d.text((cx, cy), "x  " + item, font=font(10), fill=(120, 30, 30))

    # ---- Footer ---------------------------------------------------------
    foot = ("Sources checked 4 Dec 2026  ·  All 50 stories from Friday 4 December 2026  ·  "
            "Built for make.fun")
    ff = font(9)
    d.text(((W - ff.getlength(foot)) / 2, 1011), foot, font=ff, fill=MUTED)

    img.save(OUT, optimize=True)
    print("saved %s %dx%d" % (OUT, W, H))


if __name__ == "__main__":
    main()
