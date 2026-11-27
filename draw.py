"""Render a 1024x1024 editorial poster for Friday 27 November 2026.

Every mark is drawn here with Pillow. No photographs, no downloaded art, no
network. The layout leads with the two defining stories of the day, then a
nine-card grid and a foot strip of shorter reports, so a reader can see the
day's news at a glance.

Rebuild with: python3 draw.py
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_BASE = "/System/Library/Fonts/Supplemental/"

INK = (244, 248, 252)
MUTED = (163, 181, 199)
RED = (231, 76, 72)
AMBER = (242, 184, 72)
TEAL = (72, 183, 168)
BLUE = (92, 153, 224)
VIOLET = (170, 133, 216)
CARD = (22, 36, 51)
EDGE = (38, 56, 74)


def face(filename, size):
    return ImageFont.truetype(FONT_BASE + filename, size)


DISPLAY = face("Arial Black.ttf", 60)
HEAD = face("Arial Black.ttf", 24)
LABEL = face("Arial Bold.ttf", 19)
SMALL = face("Arial Bold.ttf", 15)
BODY = face("Arial.ttf", 16)
MICRO = face("Arial.ttf", 14)

canvas = Image.new("RGB", (W, H), (11, 19, 29))
pen = ImageDraw.Draw(canvas)


def wash():
    for row in range(H):
        t = row / H
        pen.line(
            [(0, row), (W, row)],
            fill=(int(11 + 7 * t), int(19 + 11 * t), int(29 + 14 * t)),
        )
    for x in range(0, W, 64):
        pen.line([(x, 150), (x, H)], fill=(22, 35, 49))
    for y in range(150, H, 64):
        pen.line([(0, y), (W, y)], fill=(22, 35, 49))


def text(x, y, value, font, color=INK):
    pen.text((x, y), value, font=font, fill=color)


def wrap(x, y, lines, font=BODY, color=MUTED, gap=22):
    for offset, line in enumerate(lines):
        text(x, y + offset * gap, line, font, color)


def lines_for(value, font, max_width):
    result = []
    current = ""
    for word in value.split():
        trial = f"{current} {word}".strip()
        if current and font.getlength(trial) > max_width:
            result.append(current)
            current = word
        else:
            current = trial
    if current:
        result.append(current)
    return result


def panel(x0, y0, x1, y1, accent):
    pen.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD, outline=EDGE, width=2)
    pen.rectangle([x0, y0, x0 + 5, y1], fill=accent)


def bolt(points, fill, width=2):
    pen.line(points, fill=fill, width=width, joint="curve")


def cloud(cx, cy, color):
    for dx, dy, r in [(-46, 8, 30), (-12, -8, 38), (26, -2, 32), (54, 10, 24)]:
        pen.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=color)


def masthead():
    pen.rectangle([0, 0, W, 8], fill=RED)
    text(48, 26, "FRIDAY", SMALL, AMBER)
    text(44, 50, "27 NOVEMBER 2026", DISPLAY, INK)
    text(60, 120, "THE DAY'S WORLD NEWS IN ONE IMAGE", SMALL, MUTED)
    pen.line([(700, 118), (976, 118)], fill=EDGE, width=2)
    text(700, 92, "ONE DAY", HEAD, TEAL)
    text(862, 96, "ONE IMAGE", SMALL, MUTED)


def storm_scene():
    panel(48, 148, 500, 404, BLUE)
    text(70, 166, "US EAST COAST STORM", HEAD, INK)
    cloud(260, 268, (44, 62, 82))
    cloud(370, 250, (54, 74, 96))
    for x in range(120, 470, 22):
        pen.line([(x, 286), (x - 10, 330)], fill=(86, 130, 168), width=2)
    bolt([(300, 280), (284, 320), (306, 318), (286, 366)], AMBER, 4)
    for bx in (96, 156, 408, 456):
        pen.rectangle([bx, 328, bx + 40, 372], fill=(30, 46, 62))
        pen.polygon([(bx - 4, 328), (bx + 20, 306), (bx + 44, 328)], fill=(38, 58, 78))
        pen.rectangle([bx + 8, 344, bx + 16, 356], fill=AMBER)
    wrap(70, 378, ["Thanksgiving storm: 800,000+ without power,", "flight delays and flood warnings from NYC south."])


def iran_scene():
    panel(524, 148, 976, 404, RED)
    text(546, 166, "IRAN WAR WIDENS", HEAD, INK)
    pen.ellipse([640, 236, 900, 356], outline=(52, 74, 96), width=2)
    text(690, 288, "STRAIT OF HORMUZ", SMALL, TEAL)
    pen.polygon([(596, 262), (676, 232), (676, 320), (596, 292)], fill=(46, 68, 90))
    pen.rectangle([608, 268, 660, 286], fill=(120, 148, 176))
    for fx in (612, 634, 652):
        pen.polygon([(fx, 268), (fx + 8, 242), (fx + 16, 268)], fill=RED)
        pen.polygon([(fx + 4, 268), (fx + 8, 250), (fx + 12, 268)], fill=AMBER)
    bolt([(908, 330), (846, 264)], RED, 4)
    pen.ellipse([898, 320, 918, 340], fill=AMBER)
    wrap(546, 378, ["Israel says it can strike without US; Trump says", "'victory at hand'. Two tankers hit mines near Oman."])


def divider(label, y):
    pen.line([(48, y + 12), (300, y + 12)], fill=EDGE, width=2)
    pen.line([(724, y + 12), (976, y + 12)], fill=EDGE, width=2)
    text(330, y, label, LABEL, AMBER)


def symbol(kind, x, y, color):
    if kind == "ship":
        pen.polygon([(x, y + 16), (x + 30, y + 16), (x + 24, y + 26), (x + 5, y + 26)], fill=color)
        pen.polygon([(x + 9, y + 15), (x + 14, y + 3), (x + 18, y + 15)], fill=RED)
    elif kind == "virus":
        pen.ellipse([x + 7, y + 7, x + 23, y + 23], fill=color)
        for a in range(0, 360, 60):
            import math
            rad = math.radians(a)
            pen.line(
                [(x + 15 + 9 * math.cos(rad), y + 15 + 9 * math.sin(rad)),
                 (x + 15 + 14 * math.cos(rad), y + 15 + 14 * math.sin(rad))],
                fill=color, width=2,
            )
    elif kind == "missile":
        pen.polygon([(x + 15, y), (x + 21, y + 18), (x + 15, y + 14), (x + 9, y + 18)], fill=color)
    elif kind == "pick":
        pen.line([(x + 6, y + 24), (x + 22, y + 6)], fill=color, width=4)
        pen.line([(x + 12, y + 4), (x + 28, y + 20)], fill=color, width=4)
    elif kind == "ballot":
        pen.rectangle([x + 4, y + 4, x + 26, y + 26], outline=color, width=2)
        pen.line([(x + 9, y + 15), (x + 14, y + 20), (x + 22, y + 9)], fill=color, width=3)
    elif kind == "euro":
        pen.ellipse([x + 5, y + 5, x + 25, y + 25], outline=color, width=3)
        pen.line([(x + 7, y + 13), (x + 19, y + 13)], fill=color, width=2)
        pen.line([(x + 7, y + 18), (x + 19, y + 18)], fill=color, width=2)
    elif kind == "satellite":
        pen.rectangle([x + 11, y + 7, x + 19, y + 23], fill=color)
        pen.rectangle([x, y + 11, x + 7, y + 19], fill=color)
        pen.rectangle([x + 23, y + 11, x + 30, y + 19], fill=color)
    elif kind == "sun":
        pen.ellipse([x + 8, y + 8, x + 22, y + 22], fill=color)
        for a in range(0, 360, 45):
            import math
            rad = math.radians(a)
            pen.line(
                [(x + 15 + 11 * math.cos(rad), y + 15 + 11 * math.sin(rad)),
                 (x + 15 + 14 * math.cos(rad), y + 15 + 14 * math.sin(rad))],
                fill=color, width=2,
            )
    else:
        pen.ellipse([x + 7, y + 7, x + 23, y + 23], outline=color, width=3)


CARDS = [
    ("HORMUZ MINES", "Two tankers hit mines off Khasab; a 2m-barrel supertanker left burning.", "ship", RED),
    ("KUWAIT STRIKE", "Two Italian technicians killed; Iran calls the attack suspicious.", "missile", RED),
    ("CONGO EBOLA", "Cases pass 12,000, nearly 6,000 dead, spread to eight provinces.", "virus", TEAL),
    ("N KOREA", "Kim Jong Un urges wider deployment of tactical nuclear weapons.", "missile", AMBER),
    ("JAVA MINE", "13 miners dead and 13 missing in a flooded West Java pit.", "pick", AMBER),
    ("ECB CHANGE", "Spain's de Cos set to succeed Lagarde as central bank president.", "euro", BLUE),
    ("ORBITAL PLAN", "US regulators approve up to a million SpaceX datacentres in orbit.", "satellite", VIOLET),
    ("SERBIA VOTE", "Early presidential election called for 27 December, speaker says.", "ballot", BLUE),
    ("JAPAN", "Tokyo inflation hits 2.9%; censure vote on the education minister.", "sun", RED),
]


def card_grid():
    gap = 16
    cw = (928 - 2 * gap) // 3
    ch = 126
    top = 456
    for index, (title, detail, glyph, accent) in enumerate(CARDS):
        col = index % 3
        row = index // 3
        x0 = 48 + col * (cw + gap)
        y0 = top + row * (ch + gap)
        panel(x0, y0, x0 + cw, y0 + ch, accent)
        symbol(glyph, x0 + 16, y0 + 14, accent)
        text(x0 + 56, y0 + 14, title, SMALL, INK)
        wrap(x0 + 18, y0 + 50, lines_for(detail, BODY, cw - 36)[:3], BODY, MUTED, 22)


def foot_strip():
    panel(48, 872, 976, 968, TEAL)
    text(66, 884, "AND ELSEWHERE", SMALL, TEAL)
    notes = [
        "Russia and Ukraine exchanged fallen soldiers' bodies at Nova Guta",
        "Australia orders LNG exporters to reserve 20% for domestic use",
        "Trump asks for a probe into the revised 4.3% US GDP figure",
        "Finland extends its closed border with Russia through 2028",
    ]
    for i, note in enumerate(notes):
        text(66, 910 + i * 14, "- " + note, MICRO, MUTED)
    pen.line([(48, 986), (976, 986)], fill=EDGE, width=1)
    text(48, 994, "EVENTS REPORTED ON 27 NOVEMBER 2026", MICRO, AMBER)
    text(748, 994, "WORLD / ONE DAY", MICRO, MUTED)


wash()
masthead()
storm_scene()
iran_scene()
divider("ALSO ON 27 NOVEMBER", 418)
card_grid()
foot_strip()
canvas.save("entry.png", optimize=True)
print(f"entry.png {canvas.size[0]}x{canvas.size[1]}")
