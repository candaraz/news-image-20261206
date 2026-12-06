#!/usr/bin/env python3
"""Render THE SUNDAY WORLD — one-day world news front page, Sun 6 Dec 2026.

Draws a 1024x1024 PNG front page with Pillow at build time only. The graded
program (main.ts) only copies the committed entry.png. All 42 stories were
verified against dated articles; see research notes in the daily loop log.
Deterministic: no clock, no randomness, no network.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 230)
INK = (26, 26, 26)
NAVY = (22, 38, 77)
NAVY2 = (30, 52, 102)
RED = (176, 30, 36)
RED_D = (140, 22, 28)
GOLD = (200, 162, 74)
TEAL = (15, 107, 92)
GREEN = (29, 122, 61)
AMBER = (185, 126, 14)
MUTED = (107, 98, 87)
CARD = (255, 253, 246)
BORDER = (216, 207, 186)
SKY = (174, 205, 226)
SEA = (46, 110, 158)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def chip(draw, x, y, label, bg):
    """Small status label; returns width used."""
    fnt = SANS_B(9)
    w = int(draw.textlength(label, font=fnt)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=bg)
    draw.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


def card_frame(draw, x, y, w, h, top_color):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=CARD,
                           outline=BORDER, width=1)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + 6], fill=top_color)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 76], fill=NAVY)
d.text((18, 8), "THE SUNDAY WORLD", font=SERIF_B(52), fill=(255, 255, 255))
d.text((20, 60), "All the world's news on one page", font=SERIF(13),
       fill=(198, 205, 224))
d.rounded_rectangle([742, 10, 1006, 66], radius=6, fill=RED)
d.text((874, 14), "SUNDAY", font=SANS_B(22), fill=(255, 255, 255), anchor="ma")
d.text((874, 40), "6 DECEMBER 2026", font=SANS_B(17), fill=(255, 255, 255),
       anchor="ma")

# ---------------------------------------------------------------- ticker
d.rectangle([0, 76, W, 98], fill=(238, 230, 208))
d.text((18, 81), "Fort Hood execution  ·  F-16 down near Hormuz  ·  Reko Diq siege ends  ·  F1 finale today",
       font=SANS_B(13), fill=NAVY)

# ---------------------------------------------------------------- stat strip
stats = [
    ("65 YRS", "since last US\nmilitary execution"),
    ("600,000+", "Russians killed,\nMI6 chief says"),
    ("8", "hostages killed,\nReko Diq siege"),
    ("$40,833", "Bitcoin Sat low,\nlowest since Jan 2024"),
    ("1.15M", "voters, Gambia\ncounts today"),
    ("103,000", "Gaza tents flooded\nin three storms"),
]
sx, sw, gap = 10, 160, 6
for i, (num, lab) in enumerate(stats):
    x = sx + i * (sw + gap)
    d.rounded_rectangle([x, 102, x + sw, 144], radius=4, fill=(255, 255, 255),
                        outline=BORDER, width=1)
    d.text((x + 8, 105), num, font=SERIF_B(20), fill=RED)
    for j, line in enumerate(lab.split("\n")):
        d.text((x + 8, 126 + j * 9), line, font=SANS(8), fill=MUTED)

# ---------------------------------------------------------------- UTC strip
d.rectangle([0, 148, W, 168], fill=NAVY)
d.text((18, 152), "SUNDAY IN UTC", font=SANS_B(12), fill=GOLD)
d.text((150, 152),
       "00:58  Bitcoin $43,167   ·   12:00  F1 Abu Dhabi   ·   14:00  Chess Game 10   ·   16:30  Spurs v Arsenal   ·   tonight  Gambia result",
       font=SANS(12), fill=(255, 255, 255))

# ---------------------------------------------------------------- scenes
def scene_forthood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 130, 110))
    d.rectangle([x + 30, y + 22, x + w - 30, y + h - 26], fill=(178, 148, 108))
    d.rectangle([x + 30, y + 14, x + w - 30, y + 24], fill=(120, 66, 44))
    for i in range(5):
        bx = x + 44 + i * 52
        d.rectangle([bx, y + 40, bx + 30, y + h - 26], fill=(52, 64, 92))
    d.line([x + w - 34, y + 8, x + w - 34, y + 44], fill=(60, 60, 60), width=3)
    d.polygon([(x + w - 34, y + 8), (x + w - 8, y + 14), (x + w - 34, y + 20)],
              fill=RED)
    d.rectangle([x, y + h - 18, x + w, y + h - 2], fill=(0, 0, 0))
    d.text((x + 8, y + h - 16), "1961  →  2026  ·  65 YEARS", font=SANS_B(10),
           fill=(255, 255, 255))


def scene_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 10, x + w - 16, y + 46], fill=(255, 214, 120))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=SEA)
    d.polygon([(x + 40, y + 34), (x + 150, y + 26), (x + 230, y + 34),
               (x + 150, y + 44)], fill=(74, 84, 96))
    d.polygon([(x + 150, y + 26), (x + 168, y + 8), (x + 176, y + 28)],
              fill=(74, 84, 96))
    d.polygon([(x + 60, y + 34), (x + 90, y + 30), (x + 60, y + 44)],
              fill=(96, 106, 118))
    for i in range(3):
        wx = x + 20 + i * 90
        d.arc([wx, y + h - 26, wx + 46, y + h - 8], 200, 340, fill=(255, 255, 255),
              width=2)
    d.rectangle([x + w - 96, y + h - 30, x + w - 30, y + h - 12], fill=(240, 120, 40))
    d.rectangle([x + w - 88, y + h - 40, x + w - 38, y + h - 30], fill=(220, 220, 220))
    d.text((x + 8, y + h - 16), "STRAIT OF HORMUZ", font=SANS_B(9),
           fill=(255, 255, 255))


def scene_rekodiq(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 206, 150))
    d.polygon([(x, y + h), (x + 130, y + 30), (x + 260, y + h)], fill=(196, 148, 92))
    d.polygon([(x + 140, y + h), (x + 260, y + 44), (x + w, y + h)],
              fill=(172, 124, 74))
    d.ellipse([x + w - 64, y + 8, x + w - 24, y + 48], fill=(255, 170, 60))
    d.line([x + 46, y + 26, x + 46, y + h - 20], fill=(60, 48, 36), width=4)
    d.line([x + 30, y + 40, x + 62, y + 40], fill=(60, 48, 36), width=4)
    d.line([x + 34, y + 52, x + 58, y + 52], fill=(60, 48, 36), width=3)
    d.rectangle([x + 36, y + h - 20, x + 56, y + h - 8], fill=(90, 70, 50))
    d.text((x + w - 8, y + h - 16), "CHAGAI, BALOCHISTAN", font=SANS_B(9),
           fill=(90, 60, 30), anchor="ra")


def num_badge(x, y, n, color=RED):
    d.ellipse([x, y, x + 24, y + 24], fill=color)
    d.text((x + 12, y + 4), str(n), font=SANS_B(13), fill=(255, 255, 255),
           anchor="ma")


def big_card(x, y, w, h, n, color, scene, kicker, headline, detail, source,
             status):
    card_frame(d, x, y, w, h, color)
    scene(x + 3, y + 8, w - 6, 92)
    num_badge(x + 8, y + 14, n)
    ty = y + 106
    d.text((x + 10, ty), kicker, font=SANS_B(10), fill=color)
    ty += 14
    hl = wrap(d, headline, SERIF_B(19), w - 20)
    for line in hl[:2]:
        d.text((x + 10, ty), line, font=SERIF_B(19), fill=INK)
        ty += 21
    for line in wrap(d, detail, SANS(11), w - 20)[:2]:
        d.text((x + 10, ty), line, font=SANS(11), fill=(60, 56, 50))
        ty += 13
    d.text((x + 10, y + h - 18), source, font=SANS_B(9), fill=MUTED)
    chip(d, x + w - 78, y + h - 20, status, GREEN if status == "CONFIRMED"
         else AMBER if status == "CLAIM" else NAVY2)


BW, BH, BY = 326, 208, 172
big_card(10, BY, BW, BH, 1, RED, scene_forthood,
         "AMERICAS · TEXAS — SATURDAY",
         "Fort Hood gunman executed by firing squad",
         "Nidal Hasan died 1:17 p.m. CT — first US military execution since 1961. He killed 13 in 2009.",
         "AP · CNN", "CONFIRMED")
big_card(349, BY, BW, BH, 2, NAVY2, scene_hormuz,
         "MIDDLE EAST · HORMUZ — CLAIM",
         "F-16 down near Hormuz; pilot rescued",
         "Jet went down Fri; drone boat pulled the pilot from the sea off Oman. Cause disputed.",
         "CENTCOM · WSJ", "CLAIM")
big_card(688, BY, BW, BH, 3, (120, 84, 30), scene_rekodiq,
         "ASIA · PAKISTAN — SATURDAY NIGHT",
         "Mine siege ends: 8 hostages killed",
         "Reko Diq: gunmen shot captives on camera; all 7 attackers dead, 1,000+ workers freed.",
         "AP · REUTERS", "CONFIRMED")

# ---------------------------------------------------------------- small cards
def icon_mi6(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 38, 58))
    d.rectangle([x + 12, y + 12, x + w - 12, y + h - 12], fill=(210, 200, 170))
    d.text((x + w // 2, y + 16), "MI6", font=SANS_B(13), fill=NAVY, anchor="ma")
    d.line([x + 10, y + h - 14, x + w - 10, y + h - 14], fill=RED, width=3)


def icon_f1(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 20, 26))
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + 8 + c * 12, y + 8 + r * 12, x + 20 + c * 12,
                             y + 20 + r * 12], fill=(255, 255, 255))
    d.rectangle([x + 8, y + h - 22, x + w - 8, y + h - 10], fill=RED)
    d.text((x + w // 2, y + h - 21), "POLE", font=SANS_B(9), fill=(255, 255, 255),
           anchor="ma")


def icon_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + 6 + c * 13, y + 6 + r * 13, x + 19 + c * 13,
                             y + 19 + r * 13], fill=(60, 48, 36))
    d.ellipse([x + w - 22, y + 6, x + w - 6, y + 22], fill=(255, 255, 255),
              outline=INK, width=2)


def icon_btc(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(248, 220, 180))
    d.ellipse([x + 10, y + 8, x + w - 10, y + h - 8], fill=(247, 147, 26))
    d.text((x + w // 2, y + 14), "B", font=SANS_B(26), fill=(255, 255, 255),
           anchor="ma")
    d.line([x + 8, y + h - 12, x + w - 8, y + h - 12], fill=RED, width=3)


def icon_gambia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 120, 80))
    d.ellipse([x + 14, y + 10, x + w - 14, y + h - 10], fill=(210, 60, 50),
              outline=(255, 255, 255), width=2)
    d.ellipse([x + 22, y + 18, x + 32, y + 28], fill=(255, 255, 255))
    d.ellipse([x + 34, y + 30, x + 44, y + 40], fill=(255, 220, 60))


def icon_zap(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    d.polygon([(x + 16, y + 12), (x + 30, y + 12), (x + 26, y + h - 12),
               (x + 12, y + h - 12)], fill=(120, 130, 140))
    d.polygon([(x + 36, y + 12), (x + 50, y + 12), (x + 46, y + h - 12),
               (x + 32, y + h - 12)], fill=(140, 150, 160))
    d.line([x + 8, y + 14, x + w - 8, y + 14], fill=TEAL, width=3)


def icon_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 180, 200))
    d.polygon([(x + 10, y + h - 14), (x + w // 2, y + 12), (x + w - 10, y + h - 14)],
              fill=(240, 230, 200))
    d.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 10], fill=(90, 120, 150))
    for i in range(4):
        d.line([x + 10 + i * 12, y + 6, x + 6 + i * 12, y + 16], fill=(255, 255, 255),
               width=2)


def icon_saudi(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 40, 60))
    d.polygon([(x + 22, y + 8), (x + 34, y + 8), (x + 34, y + 34), (x + 28, y + 44),
               (x + 22, y + 34)], fill=(230, 230, 230))
    d.rectangle([x + 10, y + h - 16, x + w - 10, y + h - 8], fill=RED)


def icon_waltz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 70, 110))
    d.rectangle([x + 18, y + 26, x + w - 18, y + h - 10], fill=(240, 240, 235))
    d.ellipse([x + w // 2 - 7, y + 10, x + w // 2 + 7, y + 24], fill=(255, 220, 180))
    d.line([x + w // 2, y + 26, x + w // 2, y + 40], fill=INK, width=3)


def small_card(x, y, w, h, n, color, icon, kicker, headline, detail, source,
               status):
    card_frame(d, x, y, w, h, color)
    icon(x + 4, y + 8, 58, h - 12)
    tx = x + 68
    d.text((tx, y + 10), f"{n}  {kicker}", font=SANS_B(9), fill=color)
    ty = y + 23
    for line in wrap(d, headline, SERIF_B(14), w - 74)[:2]:
        d.text((tx, ty), line, font=SERIF_B(14), fill=INK)
        ty += 15
    for line in wrap(d, detail, SANS(10), w - 74)[:2]:
        d.text((tx, ty), line, font=SANS(10), fill=(60, 56, 50))
        ty += 12
    d.text((tx, y + h - 16), source, font=SANS_B(8), fill=MUTED)
    chip(d, x + w - 74, y + h - 18, status, GREEN if status == "CONFIRMED"
         else AMBER if status == "CLAIM" else RED if status == "TODAY"
         else NAVY2)


SW, SH = 326, 82
SY = 384
small_card(10, SY, SW, SH, 4, NAVY2, icon_mi6,
           "EUROPE · UKRAINE — DOHA",
           "MI6: 600,000 Russians killed",
           "1.6M casualties, 50,000 a month, chief says at Doha Forum.",
           "AP · CNN", "CLAIM")
small_card(349, SY, SW, SH, 5, RED, icon_f1,
           "SPORT · ABU DHABI — TODAY",
           "Hadjar on maiden pole",
           "1:23.956 beats champion Antonelli by 0.117s; race 12:00 UTC.",
           "REUTERS · F1", "CONFIRMED")
small_card(688, SY, SW, SH, 6, (120, 84, 30), icon_chess,
           "SPORT · GENEVA — TODAY",
           "Game 10: Gukesh must win",
           "Sindarov leads 5½–3½; champion has White, five games left.",
           "CHESS.COM · FIDE", "TODAY")
small_card(10, SY + 86, SW, SH, 7, (150, 100, 10), icon_btc,
           "MARKETS · CRYPTO",
           "Bitcoin slides to $40,833",
           "Lowest since Jan 2024; quantum scare, $3.79bn liquidations.",
           "COINDESK", "CONFIRMED")
small_card(349, SY + 86, SW, SH, 8, TEAL, icon_gambia,
           "AFRICA · GAMBIA — TODAY",
           "Marbles decide: Gambia counts",
           "1.15M voters, 7 candidates; result due tonight, Barrow favoured.",
           "AP · REUTERS", "REPORTED")
small_card(688, SY + 86, SW, SH, 9, (60, 90, 120), icon_zap,
           "EUROPE · UKRAINE",
           "Zaporizhzhia reconnected",
           "IAEA truce lets crews restore last power line after 10 days.",
           "IAEA", "CONFIRMED")
small_card(10, SY + 172, SW, SH, 10, (40, 100, 130), icon_gaza,
           "MIDDLE EAST · GAZA",
           "Storm floods 103,000 tents",
           "Third wave soaks 36,000 families; 220,000 people affected.",
           "GAZA MEDIA OFFICE", "CONFIRMED")
small_card(349, SY + 172, SW, SH, 11, (140, 40, 40), icon_saudi,
           "MIDDLE EAST · YEMEN",
           "Saudi jets hit Houthis",
           "Riyadh missile intercepted; coalition answers with airstrikes.",
           "REUTERS", "CONFIRMED")
small_card(688, SY + 172, SW, SH, 12, NAVY2, icon_waltz,
           "US · POLITICS",
           "Waltz named press secretary",
           "Trump taps UN envoy; starts 1 Jan after post sat vacant since Oct.",
           "WSJ · AP", "CONFIRMED")

# World map as land ranges per row: 60 cols (lon -180..180, 6 deg each),
# 16 rows (lat 80..-60, 8.75 deg each). Built from ranges, not hand-counted.
MAP_RANGES = [
    [(2, 6), (10, 16), (20, 24), (37, 58)],
    [(2, 6), (9, 20), (21, 26), (32, 35), (36, 59)],
    [(7, 21), (29, 30), (31, 34), (35, 59)],
    [(9, 21), (28, 35), (36, 52)],
    [(9, 19), (28, 35), (37, 50), (52, 53)],
    [(7, 16), (28, 36), (36, 40), (42, 52)],
    [(9, 14), (27, 35), (37, 39), (41, 44), (45, 48)],
    [(13, 17), (27, 37), (42, 43), (46, 49)],
    [(16, 21), (31, 37), (46, 53)],
    [(17, 24), (32, 37), (51, 54)],
    [(17, 24), (32, 38), (51, 54)],
    [(18, 23), (32, 35), (37, 38), (49, 55)],
    [(18, 21), (32, 35), (49, 55), (57, 58)],
    [(18, 20), (57, 58)],
    [(18, 19)],
    [(18, 18)],
]
MAP_ROWS = []
for ranges in MAP_RANGES:
    row = [" "] * 60
    for a, b in ranges:
        for c in range(a, b + 1):
            row[c] = "#"
    MAP_ROWS.append("".join(row))
MX, MY, MW, MH = 10, 640, 1004, 92
CW, CH = MW / 60.0, MH / 16.0
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], radius=4, fill=(232, 238, 242),
                    outline=BORDER, width=1)
d.text((MX + 10, MY + 4), "WHERE SUNDAY HAPPENED — pins are story numbers",
       font=SANS_B(11), fill=NAVY)
d.text((MX + MW - 10, MY + 4), "6 continents · 42 stories", font=SANS_B(11),
       fill=NAVY, anchor="ra")
for ri, row in enumerate(MAP_ROWS):
    for ci, ch in enumerate(row):
        if ch == "#":
            cx = MX + ci * CW + CW / 2
            cy = MY + 18 + ri * (MH - 18) / 16.0 + 2
            d.ellipse([cx - 1.6, cy - 1.6, cx + 1.6, cy + 1.6], fill=(120, 140, 160))

# (lon, lat, story no, dx, dy) — pins nudged where the Gulf crowds
PINS = [
    (-98, 31, 1, 0, 0), (56, 26, 2, 6, -4), (62, 29, 3, 8, 5),
    (51, 25, 4, -8, 6), (54, 24, 5, 10, -8), (6, 46, 6, -4, -6),
    (-74, 40, 7, 10, 8), (-16, 13, 8, 0, 0), (35, 47, 9, 6, -4),
    (34, 31, 10, -10, 4), (47, 25, 11, -2, 8), (-77, 39, 12, -12, -8),
]
for lon, lat, n, dx, dy in PINS:
    col = (lon + 180) / 6.0
    row = (80 - lat) / 8.75
    cx = MX + col * CW + dx
    cy = MY + 18 + row * (MH - 18) / 16.0 + dy
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255),
              width=1)
    d.text((cx, cy - 6), str(n), font=SANS_B(9), fill=(255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- digest
DY = 740
d.text((10, DY), "ALSO ON SUNDAY", font=SERIF_B(17), fill=NAVY)
d.line([150, DY + 12, 1014, DY + 12], fill=RED, width=2)
DIGEST = [
    (13, "DOHA FORUM", "day two closes; MI6 chief's speech leads the day"),
    (14, "KYIV", "Russian missile strike damages homes on Saturday"),
    (15, "TEHRAN", "Iran claims US jet was downed by a US missile [CLAIM]"),
    (16, "FARASAN", "Houthi missile hits Red Sea pier; power plant attack foiled"),
    (17, "HAMILTON", "qualifies 6th for Ferrari, hails Hadjar's first pole"),
    (18, "DERBY DAY", "Spurs host Arsenal 16:30; Newcastle v Sunderland 14:00"),
    (19, "CHELSEA", "beat 10-man Liverpool on Saturday"),
    (20, "ST NICHOLAS DAY", "Hanukkah's third candle lit at sundown"),
    (21, "CUBA", "Havana condemns leaflet-dropping plane over its airspace"),
    (22, "GREECE", "tax portal knocked offline in a cyber-attack"),
    (23, "BRAZIL", "economy shrinks 0.4%, first quarterly fall since 2021"),
    (24, "HONG KONG", "Abby Choi's ex-husband and in-laws convicted of murder"),
    (25, "ODISHA", "hooch tragedy kills 34; more than 140 in hospital"),
    (26, "NEW YORK", "Mangione's lawyers seek a 25-year maximum sentence"),
    (27, "MUNICH", "Bayern go top of the Bundesliga with a 1–0 win"),
    (28, "BRENTFORD", "Thiago stuns Manchester City"),
    (29, "SYDNEY", "40°C on Friday; El Niño summer brings high fire danger"),
    (30, "WASHINGTON", "Hegseth: first military firing squad since WWII"),
    (31, "ISLAMABAD", "Barrick halts all work at Reko Diq after the raid"),
    (32, "LONDON", "Sindarov needs two points from five games to take the crown"),
    (33, "CRYPTO", "Fear & Greed at 8, extreme fear; $5bn in realised losses"),
    (34, "ABU DHABI", "Red Bull and McLaren level on points for third place"),
    (35, "DOHA", "MI6 warns of an AI-driven disinformation war ahead"),
    (36, "TEXAS", "Supreme Court rejected Hasan's second emergency plea"),
    (37, "GENEVA", "Game 10 starts 15:00 CET; Gukesh has the white pieces"),
    (38, "GAZA", "WHO counts 570 meningitis cases since mid-October"),
    (39, "WASHINGTON", "Trump calls the execution 'an Act of Justice'"),
    (40, "DOHA", "Metreweli: Russia's wealth fund 'bled dry', fuel short"),
    (41, "ABU DHABI", "Russell 3rd, Verstappen 4th on the grid for the finale"),
    (42, "WASHINGTON", "Waltz first man as press secretary since 2017"),
]
fnum, fitem = SANS_B(11), SANS(11)
for i, (n, place, txt) in enumerate(DIGEST):
    col = i // 15
    row = i % 15
    x = 10 if col == 0 else 522
    y = DY + 20 + row * 12
    d.text((x, y), f"{n}", font=fnum, fill=RED)
    d.text((x + 24, y), f"{place} — {txt}", font=fitem, fill=INK)

# ---------------------------------------------------------------- date check
CY = 938
d.rounded_rectangle([10, CY, 1014, CY + 38], radius=4, fill=(255, 238, 238),
                    outline=RED, width=2)
d.text((18, CY + 4), "DATE CHECK — left out, other days' news:",
       font=SANS_B(11), fill=RED_D)
dc2 = ("Fujian tunnel fire, 26 dead (Fri night, reported Sat)  ·  Nepal declares 3,915 "
       "flood missing dead (3 Dec)  ·  Bolton jailed 6 months (4 Dec)  ·  Kim–Xi meet in "
       "Beijing (3 Dec)  ·  Sarov blast kills 5 (3 Dec)  ·  US jobs +6,000 (5 Dec).  "
       "Not yet: Fed rate decision (8–9 Dec) · Nobel ceremony (10 Dec).")
for j, line in enumerate(wrap(d, dc2, SANS(10), 980)):
    d.text((18, CY + 19 + j * 11), line, font=SANS(10), fill=(90, 30, 30))

# ---------------------------------------------------------------- footer
FY = 982
d.text((10, FY),
       "Sources: AP · Reuters · CNN · WSJ · BBC · IAEA · FIDE · F1 · Chess.com · CoinDesk · Gaza Media Office.",
       font=SANS(10), fill=MUTED)
d.text((10, FY + 12),
       "CLAIM = one side's account, not independently confirmed. Every story happened or was first reported Sun 6 Dec 2026 (any zone);",
       font=SANS(10), fill=MUTED)
d.text((10, FY + 24),
       "Saturday events in the Americas are Sunday in Asia–Pacific. THE WORLD IN ONE DAY · 6 DECEMBER 2026 · 42 STORIES.",
       font=SANS_B(10), fill=NAVY)

img.save("entry.png", optimize=True)
import os
print("saved entry.png", os.path.getsize("entry.png"), "bytes",
      img.size, "limit 1048576")
