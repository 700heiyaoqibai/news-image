#!/usr/bin/env python3
"""Draw entry.png: the world news of Friday 27 November 2026 in one image.

This is the build-time art script. It is run once, by hand, in the session
that made the entry; the grader never runs it. It draws a newspaper-style
infographic with PIL (a build-machine tool) and writes ../entry.png, which
the shipped program (../main.py, standard library only) copies to the
output directory at grade time.

Layout, top to bottom, on a 1024x1024 canvas:
  masthead with the date in very large type, a red lead story, a 2x2 grid
  of four stories, one wide weather story, a ticker of briefs, sources.
Every story carries a category chip, a bold headline and a short summary,
so a viewer who missed the day can tell what happened from the image
alone. Cards auto-shrink their body text until it fits the card, and the
script asserts that nothing overflows.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
CARD = (255, 253, 247)
INK = (26, 28, 38)
BODY = (52, 55, 66)
MUTED = (120, 124, 134)
NAVY = (18, 36, 64)
GOLD = (232, 182, 76)
RULE = (203, 192, 168)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
REG = str(FONT_DIR / "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns the list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def chip(draw, x, y, text, colour):
    """A small filled category label; returns its bottom y."""
    fnt = font(BOLD, 19)
    w = draw.textlength(text, font=fnt)
    draw.rounded_rectangle([x, y, x + w + 22, y + 30], radius=6, fill=colour)
    draw.text((x + 11, y + 4), text, font=fnt, fill=(255, 255, 255))
    return y + 30


def story_card(draw, box, colour, tag, headline, body, head_size=25, body_size=19):
    """One story: accent bar, chip, wrapped headline, wrapped summary.

    Shrinks the body (then the headline) until everything fits the box,
    and asserts the fit, so text can never spill past a card's border.
    """
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=RULE, width=2)
    draw.rectangle([x0, y0 + 10, x0 + 7, y1 - 10], fill=colour)
    pad = 24
    inner = x1 - x0 - 2 * pad

    def layout(hs, bs):
        hf, bf = font(BOLD, hs), font(REG, bs)
        hl = wrap(draw, headline, hf, inner)
        bl = wrap(draw, body, bf, inner)
        bottom = y0 + 14 + 30 + 8 + len(hl) * (hs + 6) + 2 + len(bl) * (bs + 5)
        return hf, bf, hl, bl, bottom

    hf, bf, hl, bl, bottom = layout(head_size, body_size)
    while bottom > y1 - 6 and body_size > 15:
        body_size -= 1
        hf, bf, hl, bl, bottom = layout(head_size, body_size)
    while bottom > y1 - 6 and head_size > 20:
        head_size -= 1
        hf, bf, hl, bl, bottom = layout(head_size, body_size)
    assert bottom <= y1 - 6, f"card {tag} overflows: bottom {bottom} > {y1 - 6}"

    y = chip(draw, x0 + pad, y0 + 14, tag, colour) + 8
    for line in hl:
        draw.text((x0 + pad, y), line, font=hf, fill=INK)
        y += head_size + 6
    y += 2
    for line in bl:
        draw.text((x0 + pad, y), line, font=bf, fill=BODY)
        y += body_size + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.rectangle([0, 150, W, 156], fill=GOLD)
    d.text((44, 16), "THE WORLD IN ONE DAY", font=font(BOLD, 25), fill=GOLD)
    d.text((42, 44), "27 NOVEMBER 2026", font=font(SERIF_BOLD, 62), fill=(255, 255, 255))
    d.text((46, 118), "FRIDAY  ·  WORLD NEWS IN ONE IMAGE", font=font(BOLD, 20), fill=(196, 208, 226))

    # --- Lead story ------------------------------------------------------
    story_card(
        d, [36, 172, 988, 386], (185, 28, 28),
        "CONFLICT · KUWAIT",
        "Drone strike in Kuwait kills two Italian technicians",
        "Rheinmetall technicians maintaining Kuwait's air-defence systems "
        "were killed. Kuwait and Italy blame Iran; Tehran denies it, "
        "calling the strike a false flag.",
        head_size=32, body_size=21,
    )

    # --- Grid of four ----------------------------------------------------
    story_card(
        d, [36, 402, 500, 590], (180, 83, 9),
        "TRADE · WORLD",
        "US trading partners reject new tariff case",
        "China, Japan and the EU reject Washington's Section 301 case for "
        "duties on 14 economies. Beijing faces 20%, which could double.",
        head_size=24, body_size=18,
    )
    story_card(
        d, [524, 402, 988, 590], (6, 95, 70),
        "ECONOMY · EUROPE",
        "De Cos chosen to lead the European Central Bank",
        "Spain's former central bank governor Pablo Hernández de Cos will "
        "succeed Christine Lagarde — the first Spaniard to lead the ECB.",
        head_size=24, body_size=18,
    )
    story_card(
        d, [36, 606, 500, 794], (29, 78, 216),
        "POLITICS · EUROPE",
        "EU budget talks stall over aid for Ukraine",
        "The Brussels summit deadlocks over the 2028–34 budget and a "
        "€45 billion loan for Ukraine in 2027. Leaders try again in December.",
        head_size=24, body_size=18,
    )
    story_card(
        d, [524, 606, 988, 794], (124, 58, 237),
        "HEALTH · AFRICA",
        "Congo Ebola cases pass 12,000",
        "12,021 confirmed cases and 5,904 deaths — the fastest-growing "
        "Ebola outbreak on record. Fighting blocks aid teams.",
        head_size=24, body_size=18,
    )

    # --- Wide weather story ----------------------------------------------
    story_card(
        d, [36, 810, 988, 946], (3, 105, 161),
        "WEATHER · AMERICAS",
        "Thanksgiving nor'easter batters the US East Coast",
        "Flooding and downed trees cut power to hundreds of thousands, "
        "snarled holiday travel and postponed New York's Thanksgiving parade.",
        head_size=27, body_size=19,
    )

    # --- Ticker of briefs + sources ---------------------------------------
    d.rectangle([0, 962, W, H], fill=NAVY)
    tf = font(REG, 16)
    ticker = (
        "ALSO TODAY — Hormuz: Iran says two tankers struck naval mines  ·  "
        "UK net migration falls to 77,000, lowest since 1997  ·  "
        "Guinea-Bissau junta delays civilian rule to 2028  ·  "
        "UN sees zero growth in world sea trade in 2026"
    )
    ty = 968
    for line in wrap(d, ticker, tf, W - 88)[:2]:
        d.text((44, ty), line, font=tf, fill=(232, 236, 244))
        ty += 20
    d.text(
        (44, 1010),
        "Sources: BBC · Associated Press · Reuters · The Guardian · Politico Europe · UNCTAD — as reported on 27 November 2026",
        font=font(REG, 12), fill=(150, 162, 182),
    )

    out = Path(__file__).resolve().parent.parent / "entry.png"
    img.save(out, optimize=True)
    print("wrote", out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
