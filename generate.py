#!/usr/bin/env python3
"""Build the make.fun news-image entry for Sunday 29 November 2026.

Draws a 1024x1024 newspaper front page, "THE WORLD IN ONE DAY",
with PIL and the DejaVu fonts on this machine. Run from anywhere;
it writes entry.png next to this file.
"""

from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
MARGIN = 40

PAPER = (251, 247, 236)
INK = (26, 26, 26)
TEAL = (13, 59, 59)
GOLD = (217, 164, 65)
RULE = (196, 186, 164)
CARD = (239, 232, 211)
MUTED = (110, 104, 90)
WHITE = (255, 255, 255)
CREAM = (235, 228, 205)

RED = (176, 42, 48)
ORANGE = (198, 92, 24)
BLUE = (38, 92, 150)
NAVY = (38, 62, 96)
PURPLE = (122, 58, 130)

FONT_DIR = "/usr/share/fonts/truetype"
FONT_FILES = {
    "serif": "dejavu/DejaVuSerif.ttf",
    "serif_bold": "dejavu/DejaVuSerif-Bold.ttf",
    "sans": "dejavu/DejaVuSans.ttf",
    "sans_bold": "dejavu/DejaVuSans-Bold.ttf",
}

_cache: dict = {}


def font(kind: str, size: int) -> ImageFont.FreeTypeFont:
    """Load (and cache) one DejaVu face at the requested size."""
    key = (kind, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(
            os.path.join(FONT_DIR, FONT_FILES[kind]), size
        )
    return _cache[key]


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, width: float) -> list[str]:
    """Greedy word wrap of *text* to lines no wider than *width* px."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    """Draw stacked lines; return the y just below the last one."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_tracked(draw, cx, y, text, fnt, fill, tracking=8):
    """Draw *text* centred on cx with extra space between letters."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def draw_masthead(draw) -> int:
    """Dark teal banner with the paper name and the date. Returns bottom y."""
    draw.rectangle([0, 0, PAGE_W, 112], fill=TEAL)
    title = "THE WORLD IN ONE DAY"
    tf = font("serif_bold", 60)
    draw.text(
        ((PAGE_W - draw.textlength(title, font=tf)) / 2, 14),
        title,
        font=tf,
        fill=WHITE,
    )
    draw_tracked(
        draw, PAGE_W / 2, 82, "SUNDAY, 29 NOVEMBER 2026",
        font("sans_bold", 21), GOLD, tracking=9,
    )
    draw.rectangle([0, 112, PAGE_W, 116], fill=GOLD)
    return 116


def draw_ballot_card(draw, x0, y0, x1, y1):
    """Small framed card: a ballot slip dropping into a Spanish-flag box."""
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10,
                           fill=CARD, outline=INK, width=2)
    draw.text((x0 + 16, y0 + 12), "SPAIN VOTES",
              font=font("sans_bold", 16), fill=TEAL)
    bx0, bx1 = x0 + 38, x1 - 38
    by0, by1 = y0 + 62, y1 - 14
    # ballot slip poking out of the slot
    slip_x0, slip_x1 = (bx0 + bx1) / 2 - 24, (bx0 + bx1) / 2 + 24
    draw.rectangle([slip_x0, by0 - 24, slip_x1, by0 + 2], fill=WHITE,
                   outline=INK, width=2)
    for i, ly in enumerate((by0 - 17, by0 - 11, by0 - 5)):
        draw.line([slip_x0 + 6, ly, slip_x1 - 6, ly], fill=MUTED, width=2)
    # slot across the top of the box
    draw.rectangle([bx0 - 6, by0 - 4, bx1 + 6, by0 + 4], fill=INK)
    # Spanish stripes: red, yellow (double), red
    h = by1 - by0
    draw.rectangle([bx0, by0, bx1, by0 + h / 4], fill=(170, 21, 27))
    draw.rectangle([bx0, by0 + h / 4, bx1, by0 + 3 * h / 4], fill=(241, 191, 0))
    draw.rectangle([bx0, by0 + 3 * h / 4, bx1, by1], fill=(170, 21, 27))
    draw.rectangle([bx0, by0, bx1, by1], outline=INK, width=2)


def draw_lead(draw, y) -> int:
    """Lead story on the left, ballot card on the right. Returns bottom y."""
    top = y
    card_w = 272
    text_w = PAGE_W - 2 * MARGIN - card_w - 24
    draw.text((MARGIN, y), "MADRID, SPAIN",
              font=font("sans_bold", 17), fill=RED)
    y += 24
    head = wrap(draw, "Spain votes in snap election",
                font("serif_bold", 38), text_w)
    y = draw_lines(draw, MARGIN, y, head, font("serif_bold", 38),
                   INK, 46)
    y += 6
    body = (
        "Polls open 09:00-20:00 CET as 38.7 million Spaniards choose "
        "350 Congress seats. Polls favour the conservative People's "
        "Party; a government with the far right would be a first "
        "since Franco."
    )
    y = draw_lines(draw, MARGIN, y,
                   wrap(draw, body, font("serif", 21), text_w),
                   font("serif", 21), INK, 28)
    draw_ballot_card(draw, PAGE_W - MARGIN - card_w, top,
                     PAGE_W - MARGIN, y - 6)
    return y


def draw_sun(draw, x, y, s, color):
    cx, cy = x + s / 2, y + s / 2
    for k in range(8):
        import math
        a = math.radians(k * 45)
        draw.line([cx + 17 * math.cos(a), cy + 17 * math.sin(a),
                   cx + 25 * math.cos(a), cy + 25 * math.sin(a)],
                  fill=color, width=4)
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=color)


def draw_drone(draw, x, y, s, color):
    cx, cy = x + s / 2, y + s / 2
    for px, py in ((x + 9, y + 9), (x + s - 9, y + 9),
                   (x + 9, y + s - 9), (x + s - 9, y + s - 9)):
        draw.line([cx, cy, px, py], fill=color, width=3)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8],
                     outline=color, width=3)
    draw.ellipse([cx - 11, cy - 7, cx + 11, cy + 7], fill=color)
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=WHITE)


def draw_target(draw, x, y, s, color):
    cx, cy = x + s / 2, y + s / 2
    for r in (21, 14, 7):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                     outline=color, width=3)
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)


def draw_quake(draw, x, y, s, color):
    pts = [(x + 7, y + 30), (x + 16, y + 30), (x + 22, y + 14),
           (x + 28, y + 46), (x + 34, y + 22), (x + 40, y + 38),
           (x + 46, y + 30), (x + 53, y + 30)]
    draw.line(pts, fill=color, width=3, joint="curve")


def draw_rocket(draw, x, y, s, color):
    cx = x + s / 2
    draw.polygon([(cx, y + 5), (cx - 9, y + 24), (cx + 9, y + 24)],
                 fill=color)
    draw.rectangle([cx - 9, y + 24, cx + 9, y + 44], fill=color)
    draw.ellipse([cx - 4, y + 28, cx + 4, y + 36], fill=WHITE)
    draw.polygon([(cx - 9, y + 38), (cx - 18, y + 50), (cx - 9, y + 48)],
                 fill=color)
    draw.polygon([(cx + 9, y + 38), (cx + 18, y + 50), (cx + 9, y + 48)],
                 fill=color)
    draw.polygon([(cx - 5, y + 44), (cx + 5, y + 44), (cx, y + 56)],
                 fill=ORANGE)


def draw_lock(draw, x, y, s, color):
    cx = x + s / 2
    draw.arc([x + 20, y + 8, x + 40, y + 30], start=180, end=0,
             fill=color, width=4)
    draw.rounded_rectangle([x + 14, y + 26, x + 46, y + 52], radius=5,
                           fill=color)
    draw.ellipse([cx - 3.5, y + 34, cx + 3.5, y + 41], fill=WHITE)
    draw.rectangle([cx - 2, y + 38, cx + 2, y + 46], fill=WHITE)


ICON_DRAWERS = {
    "sun": draw_sun,
    "drone": draw_drone,
    "target": draw_target,
    "quake": draw_quake,
    "rocket": draw_rocket,
    "lock": draw_lock,
}

STORIES = [
    {
        "kicker": "MYANMAR", "color": ORANGE, "icon": "sun",
        "headline": "Airstrikes kill 60 in three days",
        "body": ("Witnesses say three days of military airstrikes killed "
                 "about 60 people, including 21 at a wedding in Moe Bye, "
                 "five of them children."),
    },
    {
        "kicker": "UKRAINE WAR", "color": BLUE, "icon": "drone",
        "headline": "Russian drones kill 10 civilians",
        "body": ("Russian drone attacks killed at least 10 civilians "
                 "overnight, seven of them in Nizhyn, as the war's drone "
                 "campaign grinds on."),
    },
    {
        "kicker": "GAZA", "color": RED, "icon": "target",
        "headline": "Hamas says Israel tried to kill its Gaza chief",
        "body": ("Hamas says an Israeli strike in Gaza City targeted its "
                 "leader Izz al-Din al-Hayya. He and his family survived, "
                 "the group says."),
    },
    {
        "kicker": "CALIFORNIA", "color": NAVY, "icon": "quake",
        "headline": "Magnitude 5.0 quake rattles Los Angeles",
        "body": ("A 5.0-magnitude quake struck off Manhattan Beach; "
                 "tremors were felt across Los Angeles. No major damage "
                 "was reported."),
    },
    {
        "kicker": "RIYADH", "color": TEAL, "icon": "rocket",
        "headline": "Saudi intercepts missiles aimed at capital",
        "body": ("Saudi air defences intercepted missiles as the Houthis "
                 "claimed attacks on Riyadh airport and energy sites."),
    },
    {
        "kicker": "LONDON", "color": PURPLE, "icon": "lock",
        "headline": "UK pensions hit by deliberate cyberattack",
        "body": ("The Pensions Department confirmed a deliberate "
                 "cyberattack caused an outage; payments continued, "
                 "officials said."),
    },
]


def draw_story(draw, x, y, w, story) -> int:
    """One supporting story: icon, kicker, headline, body. Returns bottom y."""
    icon = 56
    draw.rounded_rectangle([x, y, x + icon, y + icon], radius=8,
                           fill=WHITE, outline=story["color"], width=2)
    ICON_DRAWERS[story["icon"]](draw, x, y, icon, story["color"])
    tx = x + icon + 12
    draw.text((tx, y + 1), story["kicker"],
              font=font("sans_bold", 15), fill=story["color"])
    head = wrap(draw, story["headline"], font("serif_bold", 24),
                w - icon - 12)
    hy = draw_lines(draw, tx, y + 22, head, font("serif_bold", 24),
                    INK, 28)
    by = max(hy + 6, y + icon + 8)
    by = draw_lines(draw, x, by,
                    wrap(draw, story["body"], font("serif", 18), w),
                    font("serif", 18), INK, 22)
    return by


def draw_grid(draw, y) -> int:
    """Two columns x three rows of supporting stories. Returns bottom y."""
    gap = 32
    col_w = (PAGE_W - 2 * MARGIN - gap) // 2
    row_y = y
    for row in range(3):
        bottom = row_y
        for col in range(2):
            story = STORIES[row * 2 + col]
            end = draw_story(draw, MARGIN + col * (col_w + gap),
                             row_y, col_w, story)
            bottom = max(bottom, end)
        row_y = bottom + 14
    return row_y - 14


def draw_numbers(draw, y) -> int:
    """Dark band: four figures that sum the day up. Returns bottom y."""
    band_h = 80
    draw.rounded_rectangle([MARGIN, y, PAGE_W - MARGIN, y + band_h],
                           radius=10, fill=TEAL)
    draw.text((MARGIN + 20, y + 8), "THE DAY IN NUMBERS",
              font=font("sans_bold", 15), fill=GOLD)
    stats = [
        ("38.7m", "voters in Spain's snap election"),
        ("60", "killed in Myanmar airstrikes"),
        ("5.0", "quake off Los Angeles"),
        ("10", "civilians killed in drone strikes"),
    ]
    step = (PAGE_W - 2 * MARGIN - 40) // 4
    for i, (num, label) in enumerate(stats):
        sx = MARGIN + 20 + i * step
        draw.text((sx, y + 30), num, font=font("sans_bold", 28),
                  fill=WHITE)
        draw.text((sx, y + 60), label, font=font("sans", 14),
                  fill=CREAM)
    return y + band_h


def draw_sources(draw, y) -> int:
    text = ("Sources: Reuters · BBC · The Hindu · India Today · "
            "The New York Times · full list in SOURCES.md")
    fnt = font("sans", 14)
    draw.text(((PAGE_W - draw.textlength(text, font=fnt)) / 2, y),
              text, font=fnt, fill=MUTED)
    return y + 20


def draw_ticker(draw, y) -> int:
    """Black strip along the foot of the page with the rest of the day."""
    draw.rectangle([0, y, PAGE_W, PAGE_H], fill=(12, 12, 12))
    label = "ALSO TODAY:  "
    bold = font("sans_bold", 14)
    regular = font("sans", 14)
    items = [
        "Costa Rica bars UN rapporteur Albanese",
        "Spain into the Davis Cup final",
        "Gukesh-Sindarov drawn 2-2 in game 4",
        "Iran claims it downed a drone over Hormuz",
        "Netanyahu offers Eisenkot first turn as PM",
    ]
    # Two fixed lines, split at a clean item boundary.
    line1 = "  •  ".join(items[:3])
    line2 = "  •  ".join(items[3:])
    ty = y + max(8, (PAGE_H - y - 35) // 2)
    draw.text((MARGIN, ty), label, font=bold, fill=WHITE)
    draw.text((MARGIN + draw.textlength(label, font=bold), ty),
              line1, font=regular, fill=WHITE)
    draw.text((MARGIN, ty + 21), line2, font=regular, fill=WHITE)
    return PAGE_H


def build_page() -> Image.Image:
    """Compose the whole front page and return it."""
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    y = draw_lead(draw, 128)
    y += 12
    draw.line([MARGIN, y, PAGE_W - MARGIN, y], fill=RULE, width=2)
    y += 14
    y = draw_grid(draw, y)
    y += 12
    y = draw_numbers(draw, y)
    y += 6
    y = draw_sources(draw, y)
    y += 6
    draw_ticker(draw, y)
    return img


def main() -> None:
    out = Path(__file__).resolve().parent / "entry.png"
    build_page().save(out, format="PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
