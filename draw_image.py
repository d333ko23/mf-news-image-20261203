#!/usr/bin/env python3
"""Dense broadsheet: world news of Thursday 3 December 2026, one 1024x1024 image."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (250, 248, 240)
INK = (22, 22, 26)
RED = (178, 24, 24)
BLUE = (24, 58, 128)
GRAY = (96, 96, 104)
CARD = (255, 255, 252)
LINE = (190, 186, 172)
GOLD = (146, 104, 8)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def F(sz, bold=False, serif=False):
    if serif:
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    else:
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def wrap(txt, font, width):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, txt, font, width, fill=INK, lh=None, max_lines=None):
    lh = lh or font.size + 3
    lines = wrap(txt, font, width)
    if max_lines: lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

# ---------- masthead ----------
d.text((W//2, 8), "THE WORLD IN ONE DAY", font=F(34, True, True), fill=INK, anchor="ma")
d.text((W//2, 48), "THURSDAY 3 DECEMBER 2026  ·  DAY 337 OF 365  ·  39 STORIES  ·  11 REGIONS", font=F(15, True), fill=GRAY, anchor="ma")
d.line([16, 72, W-16, 72], fill=INK, width=3)
d.line([16, 78, W-16, 78], fill=INK, width=1)

# ---------- red strip ----------
d.rectangle([16, 84, W-16, 118], fill=RED)
d.text((W//2, 92), "KYIV MALL HIT · HORMUZ MINE CLAIM · HUANG ADMITS SMUGGLED CHIPS", font=F(19, True), fill=(255, 255, 255), anchor="ma")

# ---------- flagships ----------
flags = [
    ("EASTERN EUROPE", "RUSSIA HITS KYIV MALL, 3RD DAY OF STRIKES", "4+",
     "killed in Obolon mall, CCTV 08:27; Kyiv-area toll 6 dead, 53 hurt. Russia claims 2 cargo ships hit at sea. Germany pledges IRIS-T missiles; 60 Patriot interceptors still await US approval.",
     "WHY: a capital mall hit 3 days running widens the war and forces allied air-defence answers the same day.",
     "BBC · Reuters", "CONFIRMED"),
    ("MIDDLE EAST / GULF", "TANKER 'HITS MINE' IN HORMUZ, IRAN SAYS", "$96.30",
     "Brent's intraday high after the IRGC said a tanker exploded on a sea mine leaving the strait. No vessel named, no independent confirmation. Brent settled $92.94, −2.51%.",
     "WHY: the key oil chokepoint is priced as a live-fire zone; one claim moves energy markets in hours.",
     "Reuters", "CLAIM"),
    ("NORTH AMERICA", "HUANG ADMITS CHIPS SMUGGLED TO CHINA", "3h+",
     "of Senate grilling: Nvidia's CEO said computers with Nvidia chips are smuggled into China, denied knowing sales to diverters. Shares −1.3% intraday, closed −0.8%.",
     "WHY: chip supply chains, export controls and a spy scandal collide; US tech policy toward China may shift.",
     "Reuters · AP · USA Today", "CONFIRMED"),
]
fx, fw = 16, (W - 32 - 16) // 3
for i, (reg, head, big, body, why, src, status) in enumerate(flags):
    x = fx + i * (fw + 8)
    d.rectangle([x, 126, x + fw, 322], fill=CARD, outline=LINE, width=1)
    d.rectangle([x, 126, x + fw, 146], fill=BLUE)
    d.text((x + 8, 130), reg, font=F(12, True), fill=(255, 255, 255))
    d.text((x + fw - 8, 130), status, font=F(12, True), fill=(255, 220, 120), anchor="ra")
    y = para(x + 8, 152, head, F(16, True, True), fw - 16, lh=19, max_lines=3)
    d.text((x + 8, 212), big, font=F(30, True), fill=RED)
    y = para(x + 8, 246, body, F(11), fw - 16, lh=13, max_lines=3)
    y = para(x + 8, 288, why, F(10), fw - 16, fill=(60, 60, 70), lh=12, max_lines=2)
    d.text((x + 8, 308), src, font=F(10, True), fill=GRAY)

# ---------- numbers strip ----------
nums = [("BRENT", "$92.94 −2.5%"), ("BITCOIN", "$50,800 −14%"), ("S&P 500", "7,406 +0.1%"),
        ("GOLD", "$3,771 +2.5%"), ("US CLAIMS", "181k, low since 1969"), ("USD/JPY", "161.47 high"),
        ("NIKKEI", "61,610 +1.6%"), ("EL NIÑO SST", "+3.6°C record")]
d.rectangle([16, 330, W - 16, 374], fill=(238, 234, 220), outline=LINE)
nw = (W - 32) // 8
for i, (k, v) in enumerate(nums):
    x = 16 + i * nw
    d.text((x + nw // 2, 336), k, font=F(11, True), fill=GRAY, anchor="ma")
    d.text((x + nw // 2, 352), v, font=F(12, True), fill=INK, anchor="ma")

# ---------- timeline ----------
d.text((16, 382), "THE DAY IN UTC", font=F(14, True), fill=BLUE)
tl = [("02:00", "Salvadoran helicopters reported over Carrefour, Haiti"),
      ("06:27", "Explosion inside Kyiv shopping centre (CCTV)"),
      ("11:05", "Reuters: IRGC claims tanker hit sea mine in Hormuz"),
      ("14:00", "Katayama–Bessent call on yen weakness"),
      ("18:56", "ISF: 500 troops can enter Gaza within 60 days"),
      ("19:09", "Huang Senate testimony wraps after 3+ hours")]
y = 402
for t, s in tl:
    d.text((16, y), t, font=F(12, True), fill=RED)
    d.text((66, y), s, font=F(12), fill=INK)
    y += 16
d.line([16, y + 2, W - 16, y + 2], fill=LINE, width=1)

# ---------- 12 cards ----------
cards = [
    ("SOUTH ASIA", "Nepal declares 3,915 flood-missing dead", "3,292 Nepalis + 623 foreigners; disaster toll 5,366, worst since 2015 quake.", "Reuters · AP", "OFFICIAL"),
    ("MIDDLE EAST", "Winter storm floods Gaza tent camps", "20,000+ tents damaged; 1.4m people live in tents; 5-year-old drowned.", "UN OCHA · UN News", "CONFIRMED"),
    ("MIDDLE EAST", "First Gaza stabilisation troops in 60 days", "Up to 500 personnel to Rafah; mission: disarm Hamas; no US troops.", "Reuters", "OFFICIAL"),
    ("EAST ASIA", "Kim ends first state visit to China", "Dec 1–3 visit, first in 40+ years; Kim–Xi pledge deeper ties, trade.", "Reuters · KCNA", "CONFIRMED"),
    ("GLOBAL MARKETS", "Encryption warning crashes Bitcoin", "NSA post-quantum warning; BTC −14% to $50,800; ~$170bn wiped in 24h.", "Reuters · WSJ", "CONFIRMED"),
    ("WESTERN EUROPE", "Spain's right opens coalition talks", "PP + Vox bloc 186 of 350 seats; Congress Dec 23, investiture mid-Jan.", "ING · AsiaToday", "CONFIRMED"),
    ("MIDDLE EAST", "Six lawmakers revive Eisenkot's bid", "Bennett partners defect; Dec 6 deadline to form an Israeli government.", "Reuters", "CONFIRMED"),
    ("WEST AFRICA", "Migrant boat tragedy off Mauritania", "176 aboard in distress; 100+ feared dead, toll unverified (4 recorded).", "IOM · BBC", "REPORTED"),
    ("SOUTHEAST ASIA", "Deadly Papua unrest condemned", "Komnas HAM: 6 dead Jayapura, 4 Nduga; Guardian: 17 killed Wed.", "Komnas HAM · Guardian", "CONFIRMED"),
    ("EAST ASIA", "Yen slide forces Tokyo–Washington call", "Dollar hit 161.47 yen; Katayama–Bessent agree close FX coordination.", "Reuters", "CONFIRMED"),
    ("CARIBBEAN", "Haiti forces retake gang-held base", "Carrefour power plant + coast guard HQ secured with Salvadoran troops.", "Reuters", "CONFIRMED"),
    ("GLOBAL CLIMATE", "Strongest El Niño on record, WMO warns", "Strongest since 1950; Pacific +3.6°C Dec–Feb; November +2.05°C.", "WMO · Copernicus", "OFFICIAL"),
]
cy0 = 508
cw = (W - 32 - 24) // 4
ch = 118
for i, (reg, head, body, src, status) in enumerate(cards):
    x = 16 + (i % 4) * (cw + 8)
    y = cy0 + (i // 4) * (ch + 6)
    d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=1)
    d.text((x + 7, y + 5), reg, font=F(10, True), fill=BLUE)
    d.text((x + cw - 7, y + 5), status, font=F(9, True), fill=GOLD, anchor="ra")
    yy = para(x + 7, y + 20, head, F(13, True, True), cw - 14, lh=15, max_lines=2)
    yy = para(x + 7, y + 52, body, F(10), cw - 14, lh=12, max_lines=4)
    d.text((x + 7, y + ch - 15), src, font=F(9, True), fill=GRAY)

# ---------- also today + date check ----------
ay = cy0 + 3 * (ch + 6) + 4
d.text((16, ay), "ALSO TODAY", font=F(14, True), fill=BLUE)
also = [
    "Saudi: intercepted Houthi missile debris hits Riyadh tower, 4 hurt (Reuters)",
    "Denmark–France sign nuclear-deterrence framework (Reuters)",
    "S. Korea: ex-first lady Kim Keon Hee 5-year term upheld (Reuters)",
    "Lebanon: Hezbollah protests, 3rd day; 780 kg explosives case (Xinhua)",
    "Bangladesh: Hasina defers return to by Dec 31 (Reuters)",
    "Berkshire: Abel to inherit $352.3bn cash after Buffett death (InvestTimes)",
    "California: 10.17in rain Thousand Oaks; 3 dead in storm (AP)",
    "Canada: NEXCOL breach, 125,000 defence documents (CBC)",
    "UK bans public bodies paying ransoms; 72h reporting (Reuters)",
    "MLB lockout day 2: owners seek $258.2m cap (BusinessWorld)",
    "Trump calls Nobel committee 'politically controlled' (Reuters)",
    "Sport: Spurs 1–1 Fulham · Juve 2–1 Sassuolo · Chiefs 17–10 Rams",
]
colw = (W - 32 - 380) // 2
for i, s in enumerate(also):
    x = 16 + (i // 6) * colw
    yy = ay + 20 + (i % 6) * 15
    d.text((x, yy), f"{i+1}.", font=F(10, True), fill=RED)
    para(x + 20, yy, s, F(10), colw - 24, lh=12, max_lines=1)

bx = W - 16 - 372
d.rectangle([bx, ay, W - 16, ay + 112], fill=(255, 250, 230), outline=GOLD, width=2)
d.text((bx + 10, ay + 7), "DATE CHECK — READ BEFORE SHARING", font=F(12, True), fill=GOLD)
checks = [
    "• 25 killed in Ukraine was Dec 2, not Dec 3. Dec 3: 4+ mall deaths.",
    "• Hormuz mine strike is an IRGC claim; no vessel named by Reuters.",
    "• Papua '62 dead' was announced Dec 4 — not a Dec 3 figure.",
    "• Buffett death announced Dec 1; MLB lockout began Dec 2.",
    "• Status: OFFICIAL = authority · CONFIRMED = Reuters/AP/UN fact",
    "  REPORTED = single-source · CLAIM = unverified assertion.",
]
yy = ay + 27
for c in checks:
    d.text((bx + 10, yy), c, font=F(10), fill=INK); yy += 13

d.text((W // 2, H - 22), "Compiled 4 Dec 2026 from Reuters · AP · BBC · UN · WMO · AFP reporting on 3 December 2026. Every figure traces to the outlet named beside it.",
       font=F(10), fill=GRAY, anchor="ma")

img.save("entry.png")
print("saved", img.size)
