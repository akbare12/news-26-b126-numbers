# gen.py — NEWS-26 b126, layout V122 (numbers-only, by-the-numbers front page)
# Renders entry.png (1024x1024, <=1 MiB) from the verified 26 Nov 2026 canon.
# V122: masthead + DATE CHECK + timeline strip; left 70%: cards 5x2 then ALSO
# 3-col band; right rail 30%: 3 heroes stacked; bottom: full-width map strip
# with numbered pins + legend; footer. All art is drawn on its own layer and
# pasted inside its box (clamped) — no text ever sits on top of art.
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FDIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

FB = lambda s: font("DejaVuSans-Bold.ttf", s)
FR = lambda s: font("DejaVuSans.ttf", s)
FI = lambda s: font("DejaVuSans.ttf", s)  # no Sans oblique on this VM; WHY uses regular

PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (15, 42, 74)
NAVY2 = (23, 64, 110)
GOLD = (201, 162, 39)
GOLD_BG = (232, 196, 90)
RED = (178, 34, 34)
GREEN = (27, 120, 63)
GREY = (110, 110, 110)
LINE = (200, 192, 172)
CARD_BG = (255, 255, 255)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, f):
    return d.textlength(text, font=f)

def wrap(text, f, maxw):
    """Wrap to lines that fit maxw; never truncates, raises if a word is too wide."""
    words, lines, cur = text.split(" "), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            if tw(w_, f) > maxw:
                raise AssertionError("word too wide: %r (%s px > %s)" % (w_, tw(w_, f), maxw))
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_lines(text, f, maxw, maxlines, what):
    lines = wrap(text, f, maxw)
    assert len(lines) <= maxlines, "%s needs %d lines (max %d): %r" % (what, len(lines), maxlines, text)
    return lines

def para(draw, x, y, lines, f, fill=INK, lh=None):
    lh = lh or int(f.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y

# ---------------------------------------------------------------- data
HEROES = [
    dict(num="1", tag="NEW YORK", t="[C]", color=NAVY,
         head="MACY'S 100TH PARADE POSTPONED",
         deck="First weather postponement ever; the parade moves to Saturday as 60 mph gusts hit NYC.",
         why="The most iconic US Thanksgiving parade is delayed by weather for the first time ever.",
         stat="100TH EDITION · 60 MPH · SAT 08:30 ET"),
    dict(num="2", tag="STRAIT OF HORMUZ", t="[CL]", color=RED,
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck="Supertanker with 2M barrels said ablaze off Khasab; UKMTO logs a blast 50 nm west of Dubai.",
         why="The claim widens the Iran war to the world's oil chokepoint and pushed Brent to $93.8 a barrel.",
         stat="2M BARRELS  ·  BRENT $93.8 (+0.9%)"),
    dict(num="3", tag="GLOBAL MARKETS", t="[C]", color=GREEN,
         head="TRUMP TARIFFS: MARKETS REBOUND",
         deck="STOXX 600 +1.6% and MSCI +0.4% as duties on 14 partners are judged milder than feared.",
         why="Investors expect the duties not to stack on July's tariffs, easing a feared global trade shock.",
         stat="14 PARTNERS  ·  20% CHINA  ·  15% EU"),
]

CARDS = [
    ("GAZA", "[C]", "9 KILLED IN 3RD NIGHT OF STRIKES",
     "Strike in Deir al-Balah kills Hamas education official Abu Nada and his wife.",
     "9 KILLED · 3RD NIGHT"),
    ("KYIV", "[C]", "BALLISTIC STRIKE HITS MALL",
     "Missiles and 113 drones hit overnight; a Desnianskyi mall is hit, 7 hurt.",
     "7 HURT · 113 DRONES"),
    ("BOGOR", "[C]", "13 DEAD, 13 MISSING IN MINE FLOOD",
     "Illegal gold mine floods ~100 m underground after heavy rain in Bogor.",
     "13 DEAD · 13 MISSING"),
    ("JERUSALEM", "[R]", "BRIBERY CHARGE: JUDGE URGES DROP",
     "Judge urges prosecutors to drop Case 4000, the sole bribery charge.",
     "SOLE BRIBERY CHARGE"),
    ("PYONGYANG", "[C]", "KIM TOURS NUCLEAR PLANT",
     "Kim Jong Un tours a nuclear plant, pushing tactical nuclear use.",
     "TACTICAL NUKES PUSH"),
    ("WASHINGTON", "[C]", "SPACEX OK FOR 1M ORBITAL SATELLITES",
     "FCC approves 25 Nov a 1M-satellite orbital data constellation.",
     "1M SATELLITES · FCC OK"),
    ("LONDON", "[C]", "UK NET MIGRATION FALLS TO 77,000",
     "Net migration to June 2026 hits its lowest since 1997 outside the pandemic.",
     "77,000 · RECORD LOW"),
    ("MOSCOW", "[C]", "RECORD POST-SOVIET MILITARY BUDGET",
     "Russia approves record military spending as the war in Ukraine grinds on.",
     "RECORD POST-SOVIET"),
    ("BANGKOK", "[C]", "OIL DEPOT BLAST HURTS 7",
     "Blast at a Bangkok oil depot injures 7; fire out in ~30 min, output units shut.",
     "7 HURT - OUT ~30 MIN"),
    ("COLOGNE", "[C]", "2 IRAQIS HELD OVER SYNAGOGUE PLOT",
     "Two suspects held in Cologne and Heidelberg over a March plot.",
     "2 HELD IN COLOGNE"),
]

ALSO = [
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to airbases [R]",
    "Norse Atlantic suspends all flights, warns of bankruptcy [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he declines [R]",
    "Kushner calls Putin \"grandmaster of politics\" [C]",
    "Estonia decides to close border [C]",
    "Copernicus confirms longest stretch above 2\u00b0C warming [C]",
    "Nvidia reports halting AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "Philadelphia's Thanksgiving parade also cancelled [C]",
    "NYC Mayor Mamdani to miss Saturday parade after foot surgery [C]",
    "NBC to air 2025 parade rerun on Thursday [C]",
    "Balloons inflated 25 Nov, then deflated; no second inflation [CL]",
    "UKMTO Warning 223-26, 25 Nov: projectile hit tanker 18 nm east of Khasab [CL]",
    "Houthi claim strike on Ras Tanura refinery, 25 Nov [CL]",
    "Saudi defences down 2 ballistic missiles bound for Riyadh, 25 Nov [CL]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "Gold $3,572/oz, down 0.2% on Thursday [C]",
    "Nvidia -3.91% to $149.30 [C]",
    "Wall Street shut for Thanksgiving; S&P futures +0.5% [C]",
    "S&P 500 -0.25%, Nasdaq -0.62% on Wed 25 Nov [CL]",
    "Dollar flat at 103.71 [C]",
    "WTI +0.2% to $83.32 [C]",
    "Brent +3.5% to $94.61 on Wed 25 Nov [CL]",
    "Parade last halted 1942-44 for World War II, never for weather [C]",
    "NYC bars balloons over 23 mph sustained wind [C]",
    "UN rights chief Volker Turk warns of Gaza atrocities [C]",
    "Couple aged 37 and 38 killed in Kharkiv apartment strike [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Cargo ship near Odesa reportedly hit [R]",
    "Ukraine hits Savasleyka airbase; 5 jets damaged (3 MiG-31 + 2 Su-34) [C]",
    "Subkhankulovo pump station ablaze, ~1,300 km from border [C]",
    "No ship names, flags or casualties named in IRGC mine claim [R]",
]
assert len(ALSO) == 37, "ALSO must be 37, got %d" % len(ALSO)

DATE_CHECK = [
    "DATE CHECK \u2014 NOT 26 NOV: COP31 failed 22 Nov \u00b7 Shenzhou-24 launched 25 Nov \u00b7 Cairo tanker, 31 dead, 25 Nov \u00b7 Cartagena hostages freed 25 Nov",
    "Australia\u2013Solomon pact 25 Nov \u00b7 UK energy +26% announced 25 Nov \u00b7 Huawei convicted 24 Nov \u2014 all seven excluded from today's front page.",
]

TIMELINE = [
    "00:00 Riyadh missiles downed",
    "10:00 NYC wind warning",
    "Morning Europe rebounds",
    "Night Gaza strikes kill 9",
    "Sat 08:30 Parade moves",
]
for t in TIMELINE:
    assert len(t) <= 28, "timeline item too long: %r" % t

# ---------------------------------------------------------------- map pins
# lon/lat -> map px (map box x 8..640, y 796..950). Nudges keep dots apart;
# leader lines join nudged dots to their true spot.
MAP = dict(x0=8, y0=796, x1=640, y1=950)
def lonlat(lon, lat):
    x = MAP["x0"] + (lon + 180.0) / 360.0 * (MAP["x1"] - MAP["x0"])
    y = MAP["y0"] + (90.0 - lat) / 180.0 * (MAP["y1"] - MAP["y0"])
    return (x, y)

PINS = [
    ("NEW YORK", "Macy's parade", -74.0, 40.7, (0, 0)),
    ("WASHINGTON", "SpaceX FCC OK", -77.0, 38.9, (-14, 18)),
    ("LONDON", "Migration 77,000", -0.1, 51.5, (0, 0)),
    ("GAZA", "9 killed in strikes", 34.5, 31.5, (0, 0)),
    ("JERUSALEM", "Netanyahu case", 35.2, 31.8, (15, 16)),
    ("KYIV", "Mall strike, 7 hurt", 30.5, 50.45, (0, 0)),
    ("MOSCOW", "Record military budget", 37.6, 55.75, (14, -11)),
    ("RIYADH", "Missiles downed", 47.5, 24.6, (10, 22)),
    ("HORMUZ", "Tankers 'hit by mines'", 56.2, 26.2, (0, 0)),
    ("BANGKOK", "Oil depot blast", 100.5, 13.75, (0, 0)),
    ("BOGOR", "Flooded mine, 13 dead", 106.8, -6.6, (0, 0)),
    ("PYONGYANG", "Kim tours nuke plant", 125.75, 39.03, (0, 0)),
]
PIN_XY = []
for name, lab, lon, lat, (dx, dy) in PINS:
    tx, ty = lonlat(lon, lat)
    PIN_XY.append((tx + dx, ty + dy))
for i in range(len(PIN_XY)):
    for j in range(i + 1, len(PIN_XY)):
        dist = math.hypot(PIN_XY[i][0] - PIN_XY[j][0], PIN_XY[i][1] - PIN_XY[j][1])
        assert dist >= 15.0, "pins %d and %d only %.1f px apart" % (i + 1, j + 1, dist)

CONTINENTS = [
    [(60, 820), (120, 800), (180, 805), (210, 825), (200, 855), (150, 870), (100, 860), (60, 845)],
    [(210, 880), (250, 875), (265, 900), (240, 935), (215, 915)],
    [(280, 815), (320, 805), (350, 815), (340, 835), (300, 838), (280, 828)],
    [(300, 845), (350, 842), (365, 865), (350, 900), (320, 905), (300, 875)],
    [(360, 810), (480, 800), (540, 815), (545, 850), (500, 870), (430, 865), (380, 845), (360, 830)],
    [(480, 905), (530, 900), (540, 920), (500, 930), (480, 918)],
]

# ---------------------------------------------------------------- art scenes (own layer, clamped to box)
def scene_macys(box):
    x0, y0, x1, y1 = box
    w_, h_ = x1 - x0, y1 - y0
    lay = Image.new("RGBA", (w_, h_), (0, 0, 0, 0))
    a = ImageDraw.Draw(lay)
    a.rectangle([0, 0, w_, h_], fill=(168, 205, 232, 255))
    a.rectangle([0, h_ - 16, w_, h_], fill=(70, 70, 78, 255))
    for bx, by, bw, bh in [(6, h_ - 44, 22, 28), (34, h_ - 52, 18, 36), (w_ - 30, h_ - 40, 20, 24), (w_ - 56, h_ - 48, 18, 32)]:
        a.rectangle([bx, by, bx + bw, by + bh], fill=(52, 58, 66, 255))
    a.ellipse([8, 6, 62, 22], fill=(255, 255, 255, 255))
    a.ellipse([w_ - 70, 12, w_ - 8, 26], fill=(255, 255, 255, 255))
    # three giant balloons with strings
    for cx, cy, rx, ry, col in [(w_ * 0.30, 30, 26, 15, (200, 40, 40)), (w_ * 0.58, 24, 24, 14, (40, 80, 190)), (w_ * 0.82, 32, 22, 13, (230, 180, 30))]:
        a.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (255,))
        a.line([cx, cy + ry, cx - 4, h_ - 16], fill=(60, 60, 60, 255), width=1)
    return lay

def scene_hormuz(box):
    x0, y0, x1, y1 = box
    w_, h_ = x1 - x0, y1 - y0
    lay = Image.new("RGBA", (w_, h_), (0, 0, 0, 0))
    a = ImageDraw.Draw(lay)
    a.rectangle([0, 0, w_, h_], fill=(38, 52, 78, 255))
    a.rectangle([0, h_ - 22, w_, h_], fill=(20, 34, 58, 255))
    for wx in range(0, w_, 26):
        a.arc([wx, h_ - 26, wx + 22, h_ - 14], 0, 180, fill=(90, 130, 180, 255), width=2)
    # tanker hull + superstructure
    a.polygon([(14, h_ - 22), (w_ - 14, h_ - 22), (w_ - 26, h_ - 34), (26, h_ - 34)], fill=(12, 12, 14, 255))
    a.rectangle([w_ - 62, h_ - 52, w_ - 34, h_ - 34], fill=(30, 30, 34, 255))
    # flames above the deck (kept inside the box)
    for fx, fh in [(w_ * 0.30, 26), (w_ * 0.45, 34), (w_ * 0.62, 28)]:
        a.polygon([(fx - 11, h_ - 34), (fx, h_ - 34 - fh), (fx + 11, h_ - 34)], fill=(255, 140, 20, 255))
        a.polygon([(fx - 6, h_ - 34), (fx, h_ - 34 - fh + 12), (fx + 6, h_ - 34)], fill=(255, 210, 60, 255))
    a.ellipse([w_ * 0.68, 4, w_ * 0.68 + 26, 20], fill=(120, 120, 120, 255))
    a.ellipse([w_ * 0.76, 0, w_ * 0.76 + 20, 14], fill=(140, 140, 140, 255))
    # naval mine in the water, left
    mx, my = 22, h_ - 12
    a.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(40, 40, 40, 255))
    for ang in range(0, 360, 45):
        r = math.radians(ang)
        a.line([mx + 6 * math.cos(r), my + 6 * math.sin(r), mx + 10 * math.cos(r), my + 10 * math.sin(r)], fill=(40, 40, 40, 255), width=2)
    return lay

def scene_tariff(box):
    x0, y0, x1, y1 = box
    w_, h_ = x1 - x0, y1 - y0
    lay = Image.new("RGBA", (w_, h_), (0, 0, 0, 0))
    a = ImageDraw.Draw(lay)
    a.rectangle([0, 0, w_, h_], fill=(232, 240, 232, 255))
    base = h_ - 12
    a.line([10, base, w_ - 8, base], fill=(60, 60, 60, 255), width=2)
    a.line([10, 6, 10, base], fill=(60, 60, 60, 255), width=2)
    bars = [16, 12, 20, 15, 30, 38]
    bw = (w_ - 30) // len(bars)
    for i, v in enumerate(bars):
        bx0 = 16 + i * bw
        a.rectangle([bx0, base - v, bx0 + bw - 6, base], fill=(27, 120, 63, 255) if i >= 4 else (120, 160, 120, 255))
    pts = [(16 + i * bw + (bw - 6) // 2, base - v - 4) for i, v in enumerate(bars)]
    a.line(pts, fill=(178, 34, 34, 255), width=3)
    a.polygon([(pts[-1][0], pts[-1][1] - 8), (pts[-1][0] + 10, pts[-1][1] - 2), (pts[-1][0], pts[-1][1] + 2)], fill=(178, 34, 34, 255))
    return lay

SCENES = [scene_macys, scene_hormuz, scene_tariff]

# ---------------------------------------------------------------- masthead / date check / timeline
d.rectangle([0, 0, W, 56], fill=NAVY)
title = "THE WORLD IN ONE DAY"
assert tw(title, FB(30)) <= 700, "masthead title too wide"
d.text((12, 10), title, font=FB(30), fill=(255, 255, 255))
sub = "THURSDAY 26 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  10 REGIONS"
assert tw(sub, FB(12)) <= 700
d.text((13, 42), sub, font=FB(12), fill=GOLD_BG)
badge = "NEWS-26"
bw_ = tw(badge, FB(16)) + 24
d.rounded_rectangle([W - bw_ - 12, 12, W - 12, 44], radius=6, fill=GOLD)
d.text((W - bw_ - 12 + 12, 17), badge, font=FB(16), fill=NAVY)

d.rectangle([0, 56, W, 92], fill=GOLD_BG)
for i, line in enumerate(DATE_CHECK):
    assert tw(line, FB(11)) <= W - 24, "DATE CHECK line %d too wide (%.1f px)" % (i, tw(line, FB(11)))
    d.text((12, 60 + i * 15), line, font=FB(11), fill=(60, 40, 0))

d.rectangle([0, 92, W, 116], fill=(238, 234, 222))
d.line([12, 110, W - 12, 110], fill=LINE, width=2)
slots = [(12 + i * (W - 24) // 5, 12 + (i + 1) * (W - 24) // 5) for i in range(5)]
for (s0, s1), t in zip(slots, TIMELINE):
    cx = (s0 + s1) // 2
    assert tw(t, FB(10)) <= (s1 - s0) - 16, "timeline label too wide: %r" % t
    d.ellipse([cx - 4, 106, cx + 4, 114], fill=NAVY)
    d.text((cx - tw(t, FB(10)) / 2, 94), t, font=FB(10), fill=INK)

# ---------------------------------------------------------------- heroes (right rail, stacked)
RAIL_X, RAIL_W = 724, 292
HERO_Y = [(116, 336), (344, 556), (564, 764)]
for (hy0, hy1), hero in zip(HERO_Y, HEROES):
    hh = hy1 - hy0
    d.rectangle([RAIL_X, hy0, RAIL_X + RAIL_W, hy1], fill=CARD_BG, outline=LINE, width=1)
    d.rectangle([RAIL_X, hy0, RAIL_X + RAIL_W, hy0 + 20], fill=hero["color"])
    lbl = "TOP STORY %s  \u00b7  %s %s" % (hero["num"], hero["tag"], hero["t"])
    assert tw(lbl, FB(10)) <= RAIL_W - 16, "hero label too wide: %r" % lbl
    d.text((RAIL_X + 8, hy0 + 4), lbl, font=FB(10), fill=(255, 255, 255))
    art_box = (RAIL_X + 8, hy0 + 28, RAIL_X + RAIL_W - 8, hy0 + 28 + 46)
    layer = SCENES[int(hero["num"]) - 1](art_box)
    img.paste(layer, art_box[:2], layer)
    y = hy0 + 28 + 46 + 4
    head_lines = fit_lines(hero["head"], FB(15), RAIL_W - 16, 2, "hero %s head" % hero["num"])
    y = para(d, RAIL_X + 8, y, head_lines, FB(15), lh=17)
    deck_lines = fit_lines(hero["deck"], FR(11), RAIL_W - 16, 2, "hero %s deck" % hero["num"])
    deck_bottom = para(d, RAIL_X + 8, y + 2, deck_lines, FR(11), lh=12)
    why_y = deck_bottom + 2
    d.text((RAIL_X + 8, why_y), "WHY IT MATTERS", font=FB(8), fill=hero["color"])
    why_lines = fit_lines(hero["why"], FI(10), RAIL_W - 16, 2, "hero %s why" % hero["num"])
    why_bottom = para(d, RAIL_X + 8, why_y + 9, why_lines, FI(10), lh=12)
    stat_y = hy1 - 22
    assert why_bottom <= stat_y - 3, "hero %s WHY (bottom %d) hits stat bar (%d)" % (hero["num"], why_bottom, stat_y)
    assert deck_bottom < why_y, "hero %s deck overlaps WHY" % hero["num"]
    d.rectangle([RAIL_X + 8, stat_y, RAIL_X + RAIL_W - 8, stat_y + 18], fill=hero["color"])
    assert tw(hero["stat"], FB(10)) <= RAIL_W - 24, "hero %s stat too wide" % hero["num"]
    d.text((RAIL_X + 8 + (RAIL_W - 16 - tw(hero["stat"], FB(10))) / 2, stat_y + 4), hero["stat"], font=FB(10), fill=(255, 255, 255))

# ---------------------------------------------------------------- cards 5x2 (left)
LEFT_X, LEFT_W = 8, 708
CW, CH, CG = 137, 110, 6
for idx, (region, tag, head, deck, stat) in enumerate(CARDS):
    r, c = divmod(idx, 5)
    cx = LEFT_X + c * (CW + CG)
    cy = 116 + r * (CH + 6)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=CARD_BG, outline=LINE, width=1)
    d.rectangle([cx, cy, cx + CW, cy + 3], fill=NAVY2)
    kicker = "%02d  %s %s" % (idx + 1, region, tag)
    assert tw(kicker, FB(9)) <= CW - 12, "card %d kicker too wide" % (idx + 1)
    d.text((cx + 6, cy + 7), kicker, font=FB(9), fill=NAVY)
    head_lines = fit_lines(head, FB(10), CW - 12, 2, "card %d head" % (idx + 1))
    y = para(d, cx + 6, cy + 22, head_lines, FB(10), lh=12)
    deck_lines = fit_lines(deck, FR(9), CW - 12, 3, "card %d deck" % (idx + 1))
    deck_bottom = para(d, cx + 6, y + 1, deck_lines, FR(9), lh=11)
    stat_y = cy + CH - 16
    assert deck_bottom <= stat_y - 2, "card %d deck (bottom %d) hits stat (%d)" % (idx + 1, deck_bottom, stat_y)
    assert tw(stat, FB(9)) <= CW - 12, "card %d stat too wide" % (idx + 1)
    d.text((cx + 6, stat_y + 2), stat, font=FB(9), fill=RED)

# ---------------------------------------------------------------- ALSO band (left, 3 cols x 13 rows)
AX, AY, AW, AH = LEFT_X, 350, LEFT_W, 414
d.rectangle([AX, AY, AX + AW, AY + AH], fill=(255, 252, 244), outline=LINE, width=1)
d.rectangle([AX, AY, AX + AW, AY + 22], fill=NAVY)
also_head = "ALSO TODAY \u2014 37 MORE STORIES"
assert tw(also_head, FB(11)) <= AW - 16
d.text((AX + 8, AY + 5), also_head, font=FB(11), fill=(255, 255, 255))
d.text((AX + AW - tw("C = confirmed  \u00b7  R = reported  \u00b7  CL = claim", FR(9)) - 8, AY + 6),
       "C = confirmed  \u00b7  R = reported  \u00b7  CL = claim", font=FR(9), fill=GOLD_BG)
COLW = (AW - 16 - 2 * 10) // 3
ROW_H = 29
for i, item in enumerate(ALSO):
    col, row = divmod(i, 13)
    ix = AX + 8 + col * (COLW + 10)
    iy = AY + 28 + row * ROW_H
    lines = fit_lines(item, FR(9), COLW - 10, 2, "ALSO %d" % (i + 1))
    assert iy + len(lines) * 11 <= AY + 28 + (row + 1) * ROW_H, "ALSO %d overflows row" % (i + 1)
    d.text((ix, iy), "\u2022", font=FR(9), fill=NAVY)
    para(d, ix + 10, iy, lines, FR(9), lh=11)
# ALSO content checks: every item carries a literal tag; 25 Nov items carry [CL]
for i, item in enumerate(ALSO):
    assert any(t in item for t in ("[C]", "[R]", "[CL]")), "ALSO %d lacks tag" % (i + 1)
    if "25 Nov" in item:
        assert "[CL]" in item, "ALSO %d is a 25 Nov item but lacks [CL]" % (i + 1)
assert sum(1 for it in ALSO if "Ras Tanura" in it) <= 1, "Ras Tanura more than once"
assert sum(1 for it in ALSO if "Philadelphia" in it) <= 1, "Philadelphia more than once"
assert "Bangchak" not in " ".join(ALSO), "Bangchak banned"
assert "third senior Hamas official" not in " ".join(ALSO).lower()
assert "186" not in " ".join(ALSO) and "161" not in " ".join(ALSO)

# ---------------------------------------------------------------- map strip
MX0, MY0, MX1, MY1 = 8, 772, 1016, 956
d.rectangle([MX0, MY0, MX1, MY1], fill=(255, 255, 255), outline=LINE, width=1)
d.text((MX0 + 8, MY0 + 5), "WHERE IT HAPPENED \u2014 12 PINS", font=FB(11), fill=NAVY)
d.rectangle([MAP["x0"], MAP["y0"], MAP["x1"], MAP["y1"]], fill=(186, 214, 235))
for poly in CONTINENTS:
    d.polygon(poly, fill=(168, 190, 150))
for (name, lab, lon, lat, (dx, dy)), (px, py) in zip(PINS, PIN_XY):
    tx, ty = lonlat(lon, lat)
    if (dx, dy) != (0, 0):
        d.line([tx, ty, px, py], fill=GREY, width=1)
        d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=GREY)
LX = 648
for i, ((name, lab, lon, lat, _), (px, py)) in enumerate(zip(PINS, PIN_XY)):
    col, row = divmod(i, 6)
    lx = LX + col * 184
    ly = MY0 + 28 + row * 26
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
    num = str(i + 1)
    d.text((px - tw(num, FB(8)) / 2, py - 5), num, font=FB(8), fill=(255, 255, 255))
    leg = "%d %s \u2014 %s" % (i + 1, name, lab)
    assert tw(leg, FR(9)) <= 180, "legend %d too wide: %r" % (i + 1, leg)
    d.text((lx, ly), leg, font=FR(9), fill=INK)

# ---------------------------------------------------------------- footer
d.rectangle([0, 960, W, 1024], fill=NAVY)
foot1 = "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 Xinhua \u00b7 NPR \u00b7 ONS \u00b7 UKMTO \u00b7 FCC \u00b7 KCNA \u2014 figures as reported 26 Nov 2026; items marked 25 Nov happened 25 Nov."
foot2 = "news-image-20261126 \u00b7 b126 \u00b7 layout V122 \u00b7 50 stories \u00b7 10 regions \u00b7 entry rendered build-time by gen.py (PIL)"
for j, fl in enumerate((foot1, foot2)):
    assert tw(fl, FR(10)) <= W - 24, "footer line %d too wide" % j
    d.text((12, 968 + j * 20), fl, font=FR(10), fill=(220, 220, 220))

img.save(OUT)
import os
size = os.path.getsize(OUT)
assert img.size == (1024, 1024), img.size
assert size <= 1024 * 1024, "entry.png %d bytes > 1 MiB" % size
print("OK entry.png %d bytes 1024x1024" % size)
print("stories: 3 heroes + 10 cards + 37 ALSO = 50; regions: 10+")
