#!/usr/bin/env python3
"""Render news-image-20261127 v3: 'THE FRIDAY LEDGER' — Friday 27 Nov 2026.
One 1024x1024 front page, 32 stories, 10 regions, drawn with PIL primitives.
All text is agent-written; no external assets, no network at runtime.
Note: the yen sign renders as a bare 'Y' in the available font, so amounts
use 'JPY' instead. The rupee sign is likewise avoided ('Rs' / 'Sh').
"""
import os, math, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER   = (247, 243, 234)
INK     = (24, 24, 24)
GREY    = (90, 88, 82)
LGREY   = (200, 196, 186)
RULE    = (60, 58, 52)
WHITE   = (255, 255, 255)
PANEL_BG = (255, 255, 255)
LEAD_BG = (255, 255, 255)
MAP_BG  = (238, 234, 224)
DATE_BG = (253, 246, 227)
DATE_BD = (176, 124, 32)
TICK_BG = (24, 24, 24)
TICK_TX = (240, 236, 224)

REGION_COLORS = {
    "NA":    (43, 108, 176), "EU":    (76, 81, 191), "ME":    (183, 121, 31),
    "AF":    (39, 103, 73),  "SA":    (192, 86, 33),  "EA":    (197, 48, 48),
    "SEA":   (44, 122, 123), "CA":    (116, 66, 16),  "OC":    (107, 70, 193),
    "LATAM": (184, 50, 128),
}
REGION_NAMES = {
    "NA": "NORTH AMERICA", "EU": "EUROPE", "ME": "MIDDLE EAST",
    "AF": "AFRICA", "SA": "SOUTH ASIA", "EA": "EAST ASIA",
    "SEA": "SOUTHEAST ASIA", "CA": "CENTRAL ASIA", "OC": "OCEANIA",
    "LATAM": "LATIN AMERICA",
}
BAR_CODES = {"NA": "NA", "EU": "EU", "ME": "ME", "AF": "AF", "SA": "SA",
             "EA": "EA", "SEA": "SEA", "CA": "CA", "OC": "OC", "LATAM": "LA"}

FDIR = "/usr/share/fonts/truetype/noto"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)
F_SERIF_B = lambda s: font("NotoSerif-Bold.ttf", s)
F_SANS_B  = lambda s: font("NotoSans-Bold.ttf", s)
F_SANS    = lambda s: font("NotoSans-Regular.ttf", s)

def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

# ---------- drawn scenes (PIL primitives only) ----------
def scene_lead(draw, kind, x, y, w, h, accent):
    """Lead scene, 80px tall box."""
    draw.rectangle([x, y, x + w, y + h], fill=(245, 241, 232))
    cx, cy = x + w // 2, y + h // 2
    if kind == "parliament":
        bw = w - 16
        draw.rectangle([x + 8, y + 8, x + 8 + bw // 2, y + 28], fill=(43, 108, 176))
        draw.rectangle([x + 8 + bw // 2, y + 8, x + 8 + bw, y + 28], fill=(197, 48, 48))
        draw.text((x + 8 + bw // 4, y + 10), "65", font=F_SANS_B(14), fill=WHITE, anchor="ma")
        draw.text((x + 8 + 3 * bw // 4, y + 10), "65", font=F_SANS_B(14), fill=WHITE, anchor="ma")
        sx, sy = cx, y + 40
        draw.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(212, 175, 55), outline=INK)
        draw.text((sx, sy - 7), "7", font=F_SANS_B(11), fill=INK, anchor="ma")
        draw.text((cx, y + 52), "OPPORTUNITY (7 SEATS) HOLDS THE BALANCE",
                  font=F_SANS_B(10), fill=INK, anchor="ma")
        draw.text((cx, y + 66), "NATIONAL 40 (28.4%)  -  LABOUR 36 (29.9%)",
                  font=F_SANS_B(10), fill=GREY, anchor="ma")
    elif kind == "court":
        # scales, centre-left
        scx = x + w // 2 - 20
        draw.line([scx, y + 10, scx, y + 62], fill=INK, width=3)
        draw.line([scx - 26, y + 16, scx + 26, y + 16], fill=INK, width=3)
        draw.polygon([(scx - 26, y + 16), (scx - 38, y + 38), (scx - 14, y + 38)], fill=(183, 121, 31))
        draw.polygon([(scx + 26, y + 16), (scx + 14, y + 38), (scx + 38, y + 38)], fill=(183, 121, 31))
        draw.ellipse([scx - 4, y + 6, scx + 4, y + 14], fill=(183, 121, 31))
        draw.rectangle([scx - 30, y + 66, scx + 30, y + 70], fill=INK)
        # gavel, bottom right, horizontal
        gx, gy = x + w - 78, y + 58
        draw.rectangle([gx, gy, gx + 46, gy + 5], fill=(90, 70, 50))
        draw.rectangle([gx + 8, gy - 12, gx + 20, gy + 16], fill=(90, 70, 50))
        draw.rectangle([gx + 34, gy - 12, gx + 46, gy + 16], fill=(90, 70, 50))
        # plane, top left
        px, py = x + 12, y + 12
        draw.polygon([(px, py), (px + 30, py + 7), (px, py + 14)], fill=(76, 81, 191))
        draw.line([px + 8, py + 7, px + 24, py + 16], fill=(76, 81, 191), width=2)
    elif kind == "kyiv":
        draw.rectangle([x, y, x + w, y + h], fill=(26, 32, 54))
        rnd = random.Random(7)
        bx = x + 6
        while bx < x + w - 14:
            bh = rnd.randint(16, 46)
            bw2 = rnd.randint(12, 22)
            draw.rectangle([bx, y + h - bh, bx + bw2, y + h], fill=(52, 58, 86))
            for wy in range(y + h - bh + 5, y + h - 4, 10):
                draw.rectangle([bx + 3, wy, bx + 7, wy + 4], fill=(240, 200, 90))
            bx += bw2 + 3
        draw.line([x + w - 18, y + 6, x + w // 2, y + h // 2 + 4], fill=(240, 200, 90), width=3)
        draw.ellipse([x + w - 24, y + 2, x + w - 12, y + 14], fill=(255, 220, 120))
        ex, ey = x + w // 2, y + h // 2 + 4
        for ang in range(0, 360, 45):
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            draw.line([ex, ey, ex + dx * 15, ey + dy * 15], fill=(255, 140, 40), width=3)
        draw.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 180, 60))

def scene_panel(draw, kind, x, y, w, h, accent):
    """Small-panel scene, 46px tall box. All shapes stay inside the box."""
    draw.rectangle([x, y, x + w, y + h], fill=(245, 241, 232))
    cx = x + w // 2
    if kind == "radar":
        draw.polygon([(cx - 14, y + h - 4), (cx + 14, y + h - 4), (cx, y + 8)], fill=(76, 81, 191))
        draw.ellipse([cx - 5, y + 4, cx + 5, y + 14], fill=(197, 48, 48))
        for r in (13, 21):
            draw.arc([cx - r, y + 16 - r, cx + r, y + 16 + r], 200, 340, fill=(197, 48, 48), width=2)
        tx, ty = x + w - 36, y + h - 6
        draw.polygon([(tx, ty), (tx + 28, ty), (tx + 14, ty - 24)], fill=(240, 200, 40), outline=INK)
        draw.text((tx + 11, ty - 21), "!", font=F_SANS_B(15), fill=INK)
    elif kind == "boat":
        draw.polygon([(cx - 24, y + 18), (cx + 24, y + 18), (cx + 17, y + 32), (cx - 17, y + 32)], fill=(43, 108, 176))
        draw.line([cx, y + 18, cx, y + 4], fill=INK, width=2)
        draw.polygon([(cx, y + 4), (cx + 16, y + 17), (cx, y + 17)], fill=(197, 48, 48))
        for wy in (y + h - 10, y + h - 4):
            for wx in range(x + 8, x + w - 20, 15):
                draw.arc([wx, wy, wx + 15, wy + 7], 0, 180, fill=(43, 108, 176), width=2)
        draw.text((x + 8, y + 6), "6", font=F_SANS_B(13), fill=INK)
        draw.text((x + 20, y + 8), "HOME", font=F_SANS_B(9), fill=INK)
    elif kind == "shield":
        draw.polygon([(cx, y + 2), (cx + 24, y + 10), (cx + 20, y + 34), (cx, y + 44), (cx - 20, y + 34), (cx - 24, y + 10)], fill=(197, 48, 48))
        draw.polygon([(cx, y + 9), (cx + 16, y + 15), (cx + 13, y + 32), (cx, y + 38), (cx - 13, y + 32), (cx - 16, y + 15)], fill=WHITE)
        draw.ellipse([cx - 5, y + 18, cx + 5, y + 28], fill=(197, 48, 48))
        for i, bh in enumerate((8, 14, 20)):
            bx = x + w - 30 + i * 9
            draw.rectangle([bx, y + h - 4 - bh, bx + 6, y + h - 4], fill=(43, 108, 176))
    elif kind == "factory":
        draw.rectangle([x + 8, y + 18, x + w - 44, y + h - 4], fill=(90, 88, 82))
        draw.rectangle([x + w - 40, y + 6, x + w - 32, y + h - 4], fill=(90, 88, 82))
        draw.ellipse([x + w - 40, y + 0, x + w - 32, y + 8], fill=(200, 196, 186))
        for wx in range(x + 14, x + w - 50, 13):
            draw.rectangle([wx, y + 24, wx + 7, y + 31], fill=(240, 200, 90))
        for i, bh in enumerate((8, 14, 20)):
            bx = x + w - 28 + i * 9
            draw.rectangle([bx, y + h - 4 - bh, bx + 6, y + h - 4], fill=(39, 103, 73))
    elif kind == "pact":
        cols = [(39, 103, 73), (197, 48, 48), (183, 121, 31)]
        for i, c in enumerate(cols):
            fx = x + 10 + i * 15
            draw.rectangle([fx, y + 6, fx + 11, y + 22], fill=c)
            draw.line([fx + 2, y + 6, fx + 2, y + 34], fill=INK, width=1)
        draw.polygon([(cx + 6, y + 12), (cx + 28, y + 12), (cx + 28, y + 36), (cx + 6, y + 36)], fill=(24, 24, 24))
        draw.polygon([(cx + 6, y + 12), (cx + 12, y + 6), (cx + 34, y + 6), (cx + 28, y + 12)], fill=(60, 58, 52))
        draw.polygon([(cx + 28, y + 12), (cx + 34, y + 6), (cx + 34, y + 30), (cx + 28, y + 36)], fill=(90, 88, 82))
        draw.rectangle([cx + 13, y + 20, cx + 21, y + 24], fill=(212, 175, 55))
    elif kind == "shopping":
        draw.polygon([(x + 10, y + 14), (x + 40, y + 14), (x + 37, y + h - 4), (x + 13, y + h - 4)], fill=(184, 50, 128))
        draw.arc([x + 18, y + 4, x + 32, y + 20], 180, 360, fill=INK, width=2)
        draw.polygon([(x + w - 30, y + 8), (x + w - 8, y + 13), (x + w - 13, y + 28), (x + w - 30, y + 23)], fill=(240, 200, 40), outline=INK)
        ay = y + h - 10
        draw.line([x + 48, ay, x + w - 10, ay], fill=(39, 103, 73), width=3)
        draw.polygon([(x + w - 10, ay), (x + w - 19, ay - 4), (x + w - 19, ay + 4)], fill=(39, 103, 73))
    elif kind == "ballotx":
        draw.rectangle([x + 10, y + 12, x + 48, y + h - 6], fill=(90, 70, 50))
        draw.rectangle([x + 14, y + 7, x + 44, y + 12], fill=(60, 46, 32))
        draw.rectangle([x + 23, y + 0, x + 35, y + 7], fill=WHITE, outline=INK)
        draw.line([x + 54, y + 8, x + w - 8, y + h - 8], fill=(197, 48, 48), width=5)
        draw.line([x + w - 8, y + 8, x + 54, y + h - 8], fill=(197, 48, 48), width=5)
    elif kind == "coins":
        draw.text((x + 10, y + 2), "2013", font=F_SANS_B(11), fill=GREY)
        for i in range(4):
            cy2 = y + h - 6 - i * 6
            draw.ellipse([x + 12, cy2 - 4, x + 42, cy2 + 4], fill=(212, 175, 55), outline=(150, 120, 40))
        draw.line([x + w - 32, y + h - 16, x + w - 23, y + h - 6], fill=(39, 103, 73), width=4)
        draw.line([x + w - 23, y + h - 6, x + w - 6, y + h - 24], fill=(39, 103, 73), width=4)
    elif kind == "courthouse":
        draw.polygon([(x + 8, y + 14), (cx - 14, y + 2), (x + w - 8, y + 14)], fill=(76, 81, 191))
        for i in range(3):
            colx = x + 16 + i * ((w - 40) // 2)
            draw.rectangle([colx, y + 16, colx + 6, y + h - 6], fill=(200, 196, 186), outline=GREY)
        draw.rectangle([x + 8, y + h - 6, x + w - 8, y + h - 2], fill=(76, 81, 191))
        gx, gy = x + w - 34, y + h - 18
        draw.rectangle([gx, gy, gx + 26, gy + 4], fill=(90, 70, 50))
        draw.rectangle([gx + 5, gy - 7, gx + 12, gy + 10], fill=(90, 70, 50))
        draw.rectangle([gx + 19, gy - 7, gx + 26, gy + 10], fill=(90, 70, 50))
    elif kind == "globe":
        draw.ellipse([x + 8, y + 4, x + 44, y + h - 4], fill=(43, 108, 176), outline=INK)
        draw.ellipse([x + 22, y + 4, x + 30, y + h - 4], fill=None, outline=WHITE, width=1)
        draw.line([x + 8, y + h // 2, x + 44, y + h // 2], fill=WHITE, width=1)
        draw.rectangle([x + w - 28, y + 8, x + w - 21, y + 28], fill=(197, 48, 48))
        draw.rectangle([x + w - 17, y + 8, x + w - 10, y + 28], fill=(197, 48, 48))
        draw.line([x + w - 28, y + h - 8, x + w - 12, y + h - 20], fill=(39, 103, 73), width=3)
        draw.polygon([(x + w - 12, y + h - 20), (x + w - 19, y + h - 20), (x + w - 13, y + h - 13)], fill=(39, 103, 73))

# ---------- story data ----------
LEADS = [
    dict(n=1, region="OC", kind="parliament", dateline="WELLINGTON", utc="27 NOV",
         src="REUTERS", label="CONFIRMED",
         head="Hung parliament: 65-65, kingmaker holds the balance",
         deck="National 40, Labour 36. The 7-seat Opportunity Party decides who governs."),
    dict(n=2, region="SEA", kind="court", dateline="THE HAGUE / MANILA", utc="27 NOV",
         src="REUTERS", label="CONFIRMED",
         head="Duterte faces ICC trial on Monday",
         deck="Families fly to The Hague. He faces 85 murder counts; prosecutors cite up to 30,000 killed."),
    dict(n=3, region="EU", kind="kyiv", dateline="KYIV", utc="01:04 UTC",
         src="REUTERS", label="CONFIRMED",
         head="Missiles hit Kyiv overnight; 7 hurt",
         deck="Ballistic missiles struck a shopping centre and two buildings in the capital, the mayor says. Seven people are injured."),
]

PANELS = [
    dict(n=4, region="EU", kind="radar", dateline="TALLINN", utc="06:41 UTC",
         src="ESTONIAN DEFENCE FORCES", label="OFFICIAL",
         head="Baltics sound air alerts at dawn",
         deck="Shelter if a drone is seen.",
         summ="Residents told to shelter if a drone is seen."),
    dict(n=5, region="EA", kind="boat", dateline="SEOUL", utc="04:44 UTC",
         src="REUTERS", label="CONFIRMED",
         head="Six North Koreans sent home",
         deck="Six rescued from a drifting boat are repatriated by sea.",
         summ="A seventh chooses to stay in the South."),
    dict(n=6, region="EA", kind="shield", dateline="TOKYO", utc="04:02 UTC",
         src="REUTERS", label="CONFIRMED",
         head="Japan eyes JPY56.3tn defence",
         deck="A five-year plan from FY2027 worth $353bn.",
         summ="Five-year plan worth $353bn."),
    dict(n=7, region="EA", kind="factory", dateline="BEIJING", utc="27 NOV",
         src="REUTERS", label="CONFIRMED",
         head="China factory profits rise",
         deck="Industrial profits quickened in October.",
         summ="Profits quickened in October."),
    dict(n=8, region="ME", kind="pact", dateline="ISLAMABAD", utc="27 NOV",
         src="REUTERS", label="CONFIRMED",
         head="Mecca pact allies open talks",
         deck="Pakistan, Saudi Arabia and Turkey meet in Islamabad.",
         summ="First meeting since pact took effect."),
    dict(n=9, region="NA", kind="shopping", dateline="NEW YORK", utc="27 NOV",
         src="REUTERS", label="CONFIRMED",
         head="Black Friday: cautious crowds",
         deck="US consumers gear up as inflation bites.",
         summ="Retailers brace for a careful crowd."),
    dict(n=10, region="AF", kind="ballotx", dateline="NAIROBI", utc="03:00 UTC",
         src="NATION", label="REPORTED",
         head="Kenya rejects 94 parties' rules",
         deck="The electoral body throws out nomination rules.",
         summ="Rules out ahead of the next vote."),
    dict(n=11, region="AF", kind="coins", dateline="ABUJA", utc="04:57 UTC",
         src="PUNCH", label="REPORTED",
         head="Nigeria clears pension backlog",
         deck="The federal government clears arrears owed since 2013.",
         summ="Arrears owed since 2013 are cleared."),
    dict(n=12, region="SA", kind="courthouse", dateline="MUMBAI", utc="09:30 UTC",
         src="BUSINESS STANDARD", label="CONFIRMED",
         head="Tata boardroom fight in court",
         deck="Bombay High Court hears the trusts' challenge.",
         summ="Hearing 3pm; board meets 30 Nov."),
    dict(n=13, region="LATAM", kind="globe", dateline="BOGOTA", utc="01:52 UTC",
         src="NEWS FEED", label="REPORTED",
         head="Colombia halts its BRICS bid",
         deck="Bogota suspends its bid to join BRICS and its bank.",
         summ="Seeks closer ties with Washington."),
]

LIST = [
    dict(n=14, region="EA", dateline="TOKYO", utc="27 NOV", src="REUTERS", label="CONFIRMED",
         head="Tokyo inflation hits 16-month high",
         deck="Core prices bolster the case for a Bank of Japan rate rise."),
    dict(n=15, region="EA", dateline="SYDNEY", utc="27 NOV", src="REUTERS", label="CONFIRMED",
         head="Asian shares end bruising month steadier",
         deck="Stocks find footing after a rough November for the AI trade."),
    dict(n=16, region="EA", dateline="TOKYO", utc="27 NOV", src="REUTERS", label="CONFIRMED",
         head="Dollar lingers near 22-month peak",
         deck="Index steady at 103.81; yen 159.36, euro $1.0964."),
    dict(n=17, region="EA", dateline="SEOUL", utc="05:02 UTC", src="REUTERS", label="CONFIRMED",
         head="Korea exports seen up 96.8%, fastest in 50 years",
         deck="AI chip demand drives the surge, a Reuters poll finds."),
    dict(n=18, region="EU", dateline="LONDON", utc="00:01 UTC", src="SMMT", label="OFFICIAL",
         head="UK car output rises 4.8% in October",
         deck="64,141 vehicles built; third straight monthly rise."),
    dict(n=19, region="EU", dateline="WARSAW", utc="27 NOV", src="DEFENCE MINISTRY", label="REPORTED",
         head="Poland to sign Palantir AI deal today",
         deck="The signing is set for Friday."),
    dict(n=20, region="EU", dateline="LONDON", utc="27 NOV", src="REUTERS", label="REPORTED",
         head="Stocks rebound in thin holiday trade",
         deck="Nikkei +1.9%, gold +1.8% as Wall Street stays shut."),
    dict(n=21, region="ME", dateline="", utc="04:20 UTC", src="UN TRIBUNAL", label="REPORTED",
         head="UN tribunal: UNRWA firings were unproven",
         deck="Staff were sacked on Israeli claims never proven, it rules."),
    dict(n=22, region="AF", dateline="LAGOS", utc="01:52 UTC", src="VANGUARD", label="REPORTED",
         head="Six burnt to death in Lagos crash",
         deck="Twelve injured in the crash."),
    dict(n=23, region="AF", dateline="NAIROBI", utc="03:00 UTC", src="THE STANDARD", label="REPORTED",
         head="Kenya unveils Sh30bn road-safety plan",
         deck="A bid to cut deaths on the roads."),
    dict(n=24, region="AF", dateline="ACCRA", utc="04:26 UTC", src="MYJOYONLINE", label="REPORTED",
         head="One dead in Ghana anti-drug raid clash",
         deck="100 officers sent to Twifo Praso."),
    dict(n=25, region="AF", dateline="BUNIA", utc="05:01 UTC", src="CONGO TV NEWS", label="REPORTED",
         head="Fighting near Bunia disrupts Ebola trials",
         deck="Clashes 25km north of the city block WHO teams."),
    dict(n=26, region="SA", dateline="NEW DELHI", utc="27 NOV", src="BUSINESS LINE", label="REPORTED",
         head="India Cabinet meets; women's quota bill on agenda",
         deck="Women's quota bill likely to be cleared."),
    dict(n=27, region="SEA", dateline="", utc="27 NOV", src="REUTERS", label="REPORTED",
         head="The search for Vietnam's stolen pets",
         deck="Owners hunt wet markets and slaughterhouses for missing animals."),
    dict(n=28, region="SEA", dateline="BANGKOK", utc="02:30 UTC", src="REUTERS", label="REPORTED",
         head="Thai baht steady at 34.03 to the dollar",
         deck="The currency holds firm in Friday morning trade."),
    dict(n=29, region="NA", dateline="", utc="27 NOV", src="NEWS FEED", label="REPORTED",
         head="Super Bowl halftime show heads to IMAX",
         deck="Jay-Z's show will screen in cinemas worldwide on 14 February."),
    dict(n=30, region="NA", dateline="", utc="27 NOV", src="REUTERS", label="REPORTED",
         head="Canadian dollar slips before GDP data",
         deck="Investors wait for key growth figures due today."),
    dict(n=31, region="OC", dateline="CHRISTCHURCH", utc="27 NOV", src="AFP / REUTERS", label="CONFIRMED",
         head="New Zealand 131-4 at tea on day one",
         deck="Latham 59; India win toss and field."),
    dict(n=32, region="CA", dateline="ASTANA", utc="27 NOV", src="VRK NEWS", label="REPORTED",
         head="Weather closes Aktobe-Atyrau highway",
         deck="Traffic halted on a 240km stretch in western Kazakhstan."),
]

DATE_CHECK = [
    "EU budget summit fails - no deal on the EUR1.582tn budget or EUR45bn Ukraine loan.",
    "Kuwait drone attack kills 2 Italian technicians; Jazan refinery attack kills 1.",
    "Trump's Thanksgiving message lashing out at foes and immigrants.",
    "Overnight 25-26 Nov: missiles and 113 drones kill 3 in Kyiv.",
    "Gaza strikes kill 10, incl. a Hamas deputy minister.",
    "Ebola cases pass 12,000; deaths 5,904.",
]
DATE_CHECK_NOTE = "All first reported Thu 26 Nov - excluded from today's headlines."

TIMELINE = [
    ("00:01", "UK cars +4.8%"),
    ("01:04", "Missiles hit Kyiv"),
    ("01:52", "Colombia halts BRICS bid"),
    ("03:00", "Kenya rejects 94 parties"),
    ("04:02", "Japan defence plan"),
    ("04:44", "Seoul repatriates 6"),
    ("05:02", "Korea exports +96.8%"),
    ("06:41", "Baltic air alerts"),
]

TICKER = ("MARKETS   Dollar 103.81   -   Yen 159.36   -   Euro $1.0964   -   "
          "Sterling $1.3099   -   Nikkei +1.9%   -   Gold +1.8%   -   Silver +4.8%   -   "
          "Brent near high   -   Baht 34.03")

PINS = {
    1: (174.8, -41.3), 2: (121.0, 14.6), 3: (30.5, 50.5), 4: (24.7, 59.4),
    5: (127.0, 37.5), 6: (139.7, 35.7), 7: (116.4, 39.9), 8: (73.0, 33.7),
    9: (-74.0, 40.7), 10: (36.8, -1.3), 11: (7.5, 9.1), 12: (72.9, 19.1),
    13: (-74.1, 4.7),
}
PIN_NUDGE = {5: (-7, 5), 6: (7, -5), 7: (-7, -5), 8: (0, -5),
             10: (-5, 6), 11: (5, 6), 12: (0, 6)}
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 62), (-55, 47), (-70, 42), (-80, 32), (-97, 26), (-110, 23), (-125, 40), (-125, 49), (-150, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -8), (-35, -20), (-45, -30), (-60, -40), (-70, -52), (-73, -35), (-77, -20), (-80, -5)],
    [(-10, 36), (-10, 44), (-2, 48), (5, 54), (10, 58), (20, 60), (30, 70), (40, 68), (40, 55), (30, 46), (20, 40), (10, 38), (0, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (51, 11), (48, -5), (40, -15), (35, -25), (28, -33), (18, -35), (15, -25), (12, -10), (9, 0), (-5, 5)],
    [(40, 70), (60, 70), (80, 73), (100, 77), (120, 76), (140, 72), (160, 70), (178, 66), (170, 60), (160, 55), (140, 40), (130, 35), (122, 30), (110, 20), (105, 8), (100, 6), (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (55, 26), (48, 30), (42, 38), (40, 45), (30, 45)],
    [(113, -22), (120, -30), (130, -32), (140, -38), (150, -37), (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (122, -17), (114, -22)],
]

def lonlat_to_xy(lon, lat, mx, my, mw, mh):
    return mx + (lon + 180.0) / 360.0 * mw, my + (90.0 - lat) / 150.0 * mh

# ---------- build ----------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=RULE, width=3)

    # ===== masthead (0-58) =====
    d.text((14, 4), "THE FRIDAY LEDGER", font=F_SERIF_B(32), fill=INK)
    d.text((14, 40), "One image. One day. The world, Friday 27 November 2026.",
           font=F_SANS(11), fill=GREY)
    d.text((W - 14, 6), "FRIDAY 27 NOVEMBER 2026", font=F_SANS_B(15), fill=INK, anchor="ra")
    d.text((W - 14, 26), "32 STORIES  -  10 REGIONS", font=F_SANS_B(13), fill=REGION_COLORS["EA"], anchor="ra")
    d.text((W - 14, 44), "All headlines wire-dated 27 Nov 2026", font=F_SANS(10), fill=GREY, anchor="ra")
    d.line([14, 58, W - 14, 58], fill=RULE, width=2)

    # ===== 3 big leads (62-262) =====
    lead_y, lead_h = 62, 200
    lead_w, gap = 326, 8
    for i, s in enumerate(LEADS):
        x = 14 + i * (lead_w + gap)
        col = REGION_COLORS[s["region"]]
        d.rectangle([x, lead_y, x + lead_w, lead_y + lead_h], fill=LEAD_BG, outline=LGREY, width=1)
        d.rectangle([x, lead_y, x + lead_w, lead_y + 5], fill=col)
        d.ellipse([x + 8, lead_y + 12, x + 30, lead_y + 34], fill=col)
        d.text((x + 19, lead_y + 13), str(s["n"]), font=F_SANS_B(14), fill=WHITE, anchor="ma")
        d.text((x + 36, lead_y + 14), REGION_NAMES[s["region"]], font=F_SANS_B(10), fill=col)
        scene_lead(d, s["kind"], x + 8, lead_y + 38, lead_w - 16, 80, col)
        hy = lead_y + 122
        for ln in wrap(s["head"], F_SANS_B(16), lead_w - 16):
            d.text((x + 8, hy), ln, font=F_SANS_B(16), fill=INK)
            hy += 18
        hy = lead_y + 160
        for ln in wrap(s["deck"], F_SANS(11), lead_w - 16):
            d.text((x + 8, hy), ln, font=F_SANS(11), fill=GREY)
            hy += 13
        meta = f"{s['dateline']}  -  {s['utc']}  -  {s['src']}  -  {s['label']}"
        d.text((x + 8, lead_y + lead_h - 12), meta, font=F_SANS_B(8), fill=col)

    # ===== panels 4-13 (266-504), 5 x 2, each 116 high =====
    grid_y, ph, pgap = 266, 116, 6
    pw = 196
    for i, s in enumerate(PANELS):
        r, c = divmod(i, 5)
        x = 14 + c * (pw + 8)
        y = grid_y + r * (ph + pgap)
        col = REGION_COLORS[s["region"]]
        d.rectangle([x, y, x + pw, y + ph], fill=PANEL_BG, outline=LGREY, width=1)
        d.rectangle([x, y, x + pw, y + 4], fill=col)
        d.ellipse([x + 6, y + 9, x + 24, y + 27], fill=col)
        d.text((x + 15, y + 10), str(s["n"]), font=F_SANS_B(11), fill=WHITE, anchor="ma")
        d.text((x + 28, y + 11), REGION_NAMES[s["region"]], font=F_SANS_B(8), fill=col)
        scene_panel(d, s["kind"], x + 6, y + 30, pw - 12, 46, col)
        # headline, one line (guarded)
        if d.textlength(s["head"], font=F_SANS_B(11)) > pw - 12:
            print(f"OVERFLOW panel head {s['n']}: {s['head']}")
        d.text((x + 6, y + 80), s["head"], font=F_SANS_B(11), fill=INK)
        if d.textlength(s["summ"], font=F_SANS(9)) > pw - 12:
            print(f"OVERFLOW panel summ {s['n']}: {s['summ']}")
        d.text((x + 6, y + 93), s["summ"], font=F_SANS(9), fill=GREY)
        meta = f"{s['dateline']} {s['utc']} - {s['label']}"
        d.text((x + 6, y + ph - 11), meta, font=F_SANS_B(7), fill=col)

    # ===== numbered list 14-32 (508-798) =====
    list_y = 508
    d.text((14, list_y), "THE REST OF THE DAY", font=F_SANS_B(13), fill=INK)
    d.line([14, list_y + 18, W - 14, list_y + 18], fill=RULE, width=1)
    row_h, col_w = 27, 500
    for i, s in enumerate(LIST):
        col_i = 0 if i < 10 else 1
        row = i if i < 10 else i - 10
        x = 14 + col_i * (col_w + 12)
        y = list_y + 24 + row * row_h
        col = REGION_COLORS[s["region"]]
        d.rectangle([x, y + 2, x + 10, y + 12], fill=col)
        d.text((x + 5, y + 1), str(s["n"]), font=F_SANS_B(7), fill=WHITE, anchor="ma")
        d.text((x + 14, y), s["head"], font=F_SANS_B(12), fill=INK)
        meta_bits = [b for b in (s["dateline"], s["utc"]) if b]
        deck = f"{s['deck']}  -  {' '.join(meta_bits)} {s['src']}  -  {s['label']}"
        d.text((x + 14, y + 14), deck, font=F_SANS(10), fill=GREY)
        if d.textlength(deck, font=F_SANS(10)) > col_w - 14:
            print(f"OVERFLOW list {s['n']}: {deck}")

    # ===== map + date check (802-934) =====
    box_y, box_h = 802, 132
    map_x, map_w = 14, 300
    dc_x, dc_w = 322, W - 14 - 322
    d.rectangle([map_x, box_y, map_x + map_w, box_y + box_h], fill=MAP_BG, outline=LGREY, width=1)
    d.text((map_x + 8, box_y + 4), "WHERE IT HAPPENED - STORIES 1-13", font=F_SANS_B(9), fill=INK)
    mx, my, mw, mh = map_x + 4, box_y + 20, map_w - 8, box_h - 24
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=(214, 210, 198), outline=(170, 166, 154))
    for n, (lon, lat) in PINS.items():
        px, py = lonlat_to_xy(lon, lat, mx, my, mw, mh)
        nx, ny = PIN_NUDGE.get(n, (0, 0))
        px, py = px + nx, py + ny
        s = [st for st in LEADS + PANELS if st["n"] == n][0]
        col = REGION_COLORS[s["region"]]
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=col, outline=WHITE, width=1)
        d.text((px, py - 6), str(n), font=F_SANS_B(8), fill=WHITE, anchor="ma")

    d.rectangle([dc_x, box_y, dc_x + dc_w, box_y + box_h], fill=DATE_BG, outline=DATE_BD, width=2)
    d.text((dc_x + 10, box_y + 5), "DATE CHECK - NOT TODAY", font=F_SANS_B(11), fill=(120, 80, 10))
    d.text((dc_x + 10, box_y + 22), DATE_CHECK_NOTE, font=F_SANS(10), fill=GREY)
    yy = box_y + 38
    for item in DATE_CHECK:
        d.text((dc_x + 10, yy), "x  " + item, font=F_SANS(10), fill=INK)
        yy += 15

    # ===== region bar (938-958) =====
    bar_y, bar_h = 938, 20
    counts = [("NA", 3), ("EU", 5), ("ME", 2), ("AF", 6), ("SA", 2),
              ("EA", 7), ("SEA", 3), ("CA", 1), ("OC", 2), ("LATAM", 1)]
    total = sum(c for _, c in counts)
    bx = 14
    seg_w_total = W - 28
    for code, cnt in counts:
        wseg = seg_w_total * cnt / total
        col = REGION_COLORS[code]
        d.rectangle([bx, bar_y, bx + wseg, bar_y + bar_h], fill=col)
        d.text((bx + wseg / 2, bar_y + 5), f"{BAR_CODES[code]} {cnt}",
               font=F_SANS_B(8), fill=WHITE, anchor="ma")
        bx += wseg

    # ===== timeline (962-986) =====
    tl_y = 962
    d.text((14, tl_y), "FRIDAY IN UTC", font=F_SANS_B(10), fill=INK)
    d.line([14, tl_y + 14, W - 14, tl_y + 14], fill=LGREY, width=1)
    tx = 14
    seg = (W - 28) / len(TIMELINE)
    for t, ev in TIMELINE:
        d.ellipse([tx + 2, tl_y + 11, tx + 8, tl_y + 17], fill=REGION_COLORS["EA"])
        d.text((tx + 12, tl_y), t, font=F_SANS_B(9), fill=INK)
        d.text((tx + 12, tl_y + 12), ev, font=F_SANS(8), fill=GREY)
        tx += seg

    # ===== markets ticker (990-1024) =====
    tk_y = 990
    d.rectangle([0, tk_y, W, H], fill=TICK_BG)
    d.text((14, tk_y + 8), TICKER, font=F_SANS_B(11), fill=TICK_TX)
    if d.textlength(TICKER, font=F_SANS_B(11)) > W - 28:
        print("OVERFLOW ticker")

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print(f"saved {OUT} {W}x{H} {size} bytes ({size/1048576:.2f} MiB)")
    assert size <= 1048576, "entry.png over 1 MiB"

if __name__ == "__main__":
    main()
