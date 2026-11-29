#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

Renders a 1024x1024 newspaper front page, "THE WORLD IN ONE DAY",
from the fixed story copy in this file and saves entry.png beside it.
Pillow only, no network, no external images, no randomness: running
it twice gives byte-identical output.
"""

import os
from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
MARGIN = 36

NEWS = (248, 244, 236)      # newsprint
INK = (24, 24, 24)
TEAL = (15, 61, 62)         # masthead + numbers band
GOLD = (203, 164, 41)
SCARLET = (176, 32, 32)
MUTED = (112, 108, 98)
HAIR = (198, 190, 174)
SKY = (46, 110, 165)
EMBER = (198, 84, 32)
FOREST = (47, 122, 54)
PLUM = (110, 58, 120)
SLATE = (64, 84, 110)
OCHRE = (150, 104, 20)

FONT_PATH = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_PATH, name), size)


def serif_b(size):
    return load("DejaVuSerif-Bold.ttf", size)


def sans_b(size):
    return load("DejaVuSans-Bold.ttf", size)


def sans(size):
    return load("DejaVuSans.ttf", size)


def flow(draw, text, fnt, max_w):
    """Greedy wrap of `text` to lines no wider than `max_w` pixels."""
    out, current = [], ""
    for word in text.split():
        probe = (current + " " + word).strip()
        if draw.textlength(probe, font=fnt) <= max_w:
            current = probe
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def para(draw, x, y, lines, fnt, fill=INK, gap=None):
    """Draw `lines` top to bottom; return the y below the last line."""
    step = gap if gap is not None else int(fnt.size * 1.3)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def tag(draw, x, y, label, color=SCARLET):
    draw.text((x, y), label.upper(), font=sans_b(13), fill=color)
    return y + 20


# ------------------------------------------------------------------ copy

LEAD_KICKER = "Madrid, Spain"
LEAD_HEAD = "Spain votes in snap election"
LEAD_BODY = (
    "Polls open 09:00-20:00 CET as 38.7 million Spaniards choose "
    "350 Congress seats. Polls favour the conservative People's "
    "Party; a government with the far right would be a first since "
    "Franco."
)

# kicker, headline, body, accent colour, pictogram key
STORIES = [
    ("Myanmar",
     "Airstrikes kill 60 in three days",
     "Witnesses say three days of military airstrikes killed about "
     "60 people, including 21 at a wedding in Moe Bye, five of them "
     "children.",
     EMBER, "burst"),
    ("Ukraine war",
     "Russian drones kill 10 civilians",
     "Russian drone attacks killed at least 10 civilians overnight, "
     "seven of them in Nizhyn, as the war's drone campaign grinds on.",
     SKY, "drone"),
    ("Gaza",
     "Hamas says Israel tried to kill its Gaza chief",
     "Hamas says an Israeli strike in Gaza City targeted its leader "
     "Izz al-Din al-Hayya. He and his family survived, the group says.",
     SCARLET, "target"),
    ("California",
     "Magnitude 5.0 quake rattles Los Angeles",
     "A 5.0-magnitude quake struck off Manhattan Beach; tremors were "
     "felt across Los Angeles. No major damage was reported.",
     SLATE, "quake"),
    ("Riyadh",
     "Saudi intercepts missiles aimed at capital",
     "Saudi air defences intercepted missiles as the Houthis claimed "
     "attacks on Riyadh airport and energy sites.",
     TEAL, "rocket"),
    ("London",
     "UK pensions hit by deliberate cyberattack",
     "The Pensions Department confirmed a deliberate cyberattack "
     "caused an outage; payments continued, officials said.",
     PLUM, "lock"),
]

NUMBERS = [
    ("38.7m", "voters in Spain's snap election"),
    ("60", "killed in Myanmar airstrikes"),
    ("5.0", "quake off Los Angeles"),
    ("10", "civilians killed in drone strikes"),
]

TICKER = (
    "ALSO TODAY:  Costa Rica bars UN rapporteur Albanese  \u2022  "
    "Spain into the Davis Cup final  \u2022  Gukesh\u2013Sindarov drawn "
    "2\u20132 in game 4  \u2022  Iran claims it downed a drone over "
    "Hormuz  \u2022  Netanyahu offers Eisenkot first turn as PM"
)

SOURCES_LINE = (
    "Sources: Reuters \u00b7 BBC \u00b7 The Hindu \u00b7 India Today "
    "\u00b7 The New York Times \u00b7 full list in SOURCES.md"
)


# -------------------------------------------------------------- pictograms

def _burst_shape(d, cx, cy, r, colour):
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=colour)


def pic_burst(d, x, y, s, c):
    _burst_shape(d, x + s // 2, y + s // 2, 24, c)
    d.ellipse([x + s // 2 - 7, y + s // 2 - 7,
               x + s // 2 + 7, y + s // 2 + 7], fill=(255, 255, 255))


def pic_drone(d, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2
    d.ellipse([cx - 11, cy - 8, cx + 11, cy + 8], fill=c)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 255, 255))
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        px, py = cx + dx * 20, cy + dy * 14
        d.line([cx + dx * 9, cy + dy * 6, px, py], fill=c, width=3)
        d.line([px - 10, py, px + 10, py], fill=c, width=4)


def pic_target(d, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2
    for r, col in ((24, c), (17, (255, 255, 255)), (10, c)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 255, 255))


def pic_quake(d, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2
    for i, r in enumerate((8, 16, 24)):
        d.arc([cx - r, cy - r, cx + r, cy + r], -60, 60,
              fill=c, width=4)
        d.arc([cx - r, cy - r, cx + r, cy + r], 120, 240,
              fill=c, width=4)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=c)


def pic_rocket(d, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2
    d.polygon([(cx, cy - 26), (cx + 10, cy - 4), (cx + 10, cy + 12),
               (cx, cy + 20), (cx - 10, cy + 12), (cx - 10, cy - 4)],
              fill=c)
    d.polygon([(cx - 10, cy + 8), (cx - 18, cy + 22), (cx - 10, cy + 16)],
              fill=c)
    d.polygon([(cx + 10, cy + 8), (cx + 18, cy + 22), (cx + 10, cy + 16)],
              fill=c)
    d.ellipse([cx - 4, cy - 14, cx + 4, cy - 6], fill=(255, 255, 255))
    d.polygon([(cx - 5, cy + 20), (cx + 5, cy + 20), (cx, cy + 30)],
              fill=GOLD)


def pic_lock(d, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2 + 4
    d.arc([cx - 13, cy - 26, cx + 13, cy - 2], 180, 360, fill=c, width=5)
    d.rounded_rectangle([cx - 20, cy - 6, cx + 20, cy + 24], radius=6,
                        fill=c)
    d.ellipse([cx - 4, cy + 2, cx + 4, cy + 10], fill=(255, 255, 255))
    d.rectangle([cx - 2, cy + 8, cx + 2, cy + 16], fill=(255, 255, 255))


PICS = {"burst": pic_burst, "drone": pic_drone, "target": pic_target,
        "quake": pic_quake, "rocket": pic_rocket, "lock": pic_lock}


def pic_chip(d, kind, x, y, size, colour):
    d.rounded_rectangle([x, y, x + size, y + size], radius=10,
                        fill=(255, 255, 255), outline=colour, width=3)
    PICS[kind](d, x, y, size, colour)


def lead_art(d, x, y, w, h):
    """Ballot box with a Spanish-red-and-gold slip, drawn in shapes."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=8,
                        fill=(233, 224, 202), outline=INK, width=2)
    bx, by = x + 52, y + h - 96
    d.rectangle([bx, by, bx + 136, by + 76], fill=(140, 32, 32))
    d.rectangle([bx, by + 26, bx + 136, by + 50], fill=(232, 196, 60))
    d.rectangle([bx - 6, by - 12, bx + 142, by], fill=(120, 24, 24))
    d.rectangle([bx + 70, by - 12, bx + 102, by - 4], fill=INK)
    # ballot slip going in
    d.polygon([(bx + 76, by - 58), (bx + 96, by - 58), (bx + 96, by - 8),
               (bx + 76, by - 8)], fill=(255, 255, 255), outline=INK)
    d.line([bx + 80, by - 48, bx + 92, by - 48], fill=INK, width=2)
    d.line([bx + 80, by - 40, bx + 92, by - 40], fill=INK, width=2)
    d.line([bx + 80, by - 32, bx + 88, by - 32], fill=INK, width=2)
    d.text((x + 14, y + 10), "SPAIN VOTES", font=sans_b(13), fill=TEAL)


# ------------------------------------------------------------------- page

def render():
    img = Image.new("RGB", (PAGE_W, PAGE_H), NEWS)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, PAGE_W, 104], fill=TEAL)
    d.text((PAGE_W // 2, 12), "THE WORLD IN ONE DAY",
           font=serif_b(46), fill=(255, 255, 255), anchor="ma")
    d.text((PAGE_W // 2, 70), "S U N D A Y ,  2 9  N O V E M B E R  2 0 2 6",
           font=sans_b(19), fill=GOLD, anchor="ma")
    d.line([0, 104, PAGE_W, 104], fill=GOLD, width=4)

    # lead story
    y = 122
    art_w, art_h = 240, 164
    text_w = PAGE_W - 2 * MARGIN - art_w - 24
    y = tag(d, MARGIN, y, LEAD_KICKER)
    head = flow(d, LEAD_HEAD, serif_b(34), text_w)
    y = para(d, MARGIN, y, head, serif_b(34), gap=40)
    y += 6
    body = flow(d, LEAD_BODY, sans(18), text_w)
    y = para(d, MARGIN, y, body, sans(18), gap=24)
    lead_art(d, PAGE_W - MARGIN - art_w, 122, art_w, art_h)
    y = max(y, 122 + art_h) + 12
    d.line([MARGIN, y, PAGE_W - MARGIN, y], fill=HAIR, width=2)
    y += 14

    # six supporting stories: two columns, three rows
    col_w = (PAGE_W - 2 * MARGIN - 24) // 2
    row_h = 158
    for i, (kick, head, body, colour, pic) in enumerate(STORIES):
        row, col = divmod(i, 2)
        cx = MARGIN + col * (col_w + 24)
        cy = y + row * row_h
        pic_chip(d, pic, cx, cy, 64, colour)
        tx = cx + 76
        tag(d, tx, cy, kick, colour)
        hl = flow(d, head, sans_b(18), col_w - 76)
        para(d, tx, cy + 21, hl[:2], sans_b(18), gap=22)
        bl = flow(d, body, sans(14), col_w)
        para(d, cx, cy + 74, bl[:3], sans(14), gap=18)

    y = y + 3 * row_h + 4

    # numbers band
    d.rounded_rectangle([MARGIN, y, PAGE_W - MARGIN, y + 88], radius=8,
                        fill=TEAL)
    d.text((MARGIN + 16, y + 10), "THE DAY IN NUMBERS",
           font=sans_b(14), fill=GOLD)
    seg_w = (PAGE_W - 2 * MARGIN - 32) // 4
    for i, (val, lab) in enumerate(NUMBERS):
        sx = MARGIN + 16 + i * seg_w
        d.text((sx, y + 36), val, font=sans_b(20), fill=(255, 255, 255))
        lab_lines = flow(d, lab, sans(12), seg_w - 12)
        para(d, sx, y + 62, lab_lines[:1], sans(12),
             fill=(214, 214, 214), gap=15)

    y = y + 88 + 10

    # sources line, then the ticker band
    d.text((PAGE_W // 2, y), SOURCES_LINE, font=sans(11),
           fill=MUTED, anchor="ma")
    d.rectangle([0, PAGE_H - 64, PAGE_W, PAGE_H], fill=INK)
    tick_lines = flow(d, TICKER, sans_b(13), PAGE_W - 2 * MARGIN)
    para(d, MARGIN, PAGE_H - 56, tick_lines[:2], sans_b(13),
         fill=(255, 255, 255), gap=21)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    render().save(os.path.join(here, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
