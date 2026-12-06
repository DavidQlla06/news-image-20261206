#!/usr/bin/env python3
"""Generate entry.png for news-image-20261206.

Fresh code written in-session. Draws a newspaper front page summarising
Sunday 6 December 2026 world news with Pillow. No network, deterministic.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun/news-image/20261206/entry.png"

PAPER = (246, 241, 231)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (23, 42, 74)
GREY = (90, 86, 78)
PANEL = (255, 253, 247)
RULE = (17, 17, 17)
STRIP = (232, 222, 205)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.32)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, text):
    f = font(SANS_B, 18)
    draw.text((x, y), text, font=f, fill=RED)
    return y + 26


def headline(draw, x, y, text, size, max_w, fill=INK):
    f = font(SERIF_B, size)
    return draw_wrapped(draw, x, y, text, f, max_w, fill=fill,
                        leading=int(size * 1.08))


def body(draw, x, y, text, max_w, size=18):
    f = font(SANS, size)
    return draw_wrapped(draw, x, y, text, f, max_w, fill=INK,
                        leading=int(size * 1.38))


def panel(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=RULE, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- Masthead ----------
    d.rectangle([28, 18, 996, 20], fill=RULE)
    d.text((512, 28), "THE WORLD TODAY", font=font(SERIF_B, 62),
           fill=INK, anchor="mt")
    d.text((512, 100), "SUNDAY  6  DECEMBER  2026",
           font=font(SANS_B, 24), fill=RED, anchor="mt")
    d.rectangle([28, 132, 996, 135], fill=RULE)

    # ---------- Lead: Fort Hood (panel 146-396) ----------
    panel(d, 28, 146, 996, 396)
    y = kicker(d, 48, 160, "LEAD  \u00b7  UNITED STATES")
    y = headline(d, 48, y, "FORT HOOD GUNMAN EXECUTED", 44, 940)
    y = headline(d, 48, y, "BY FIRING SQUAD", 44, 940)
    body(d, 48, y + 6,
         "Nidal Hasan, the 2009 Fort Hood shooter, was executed by a "
         "14-troop firing squad Saturday and declared dead at 13:17 CT "
         "\u2014 the first U.S. military execution since 1961. Trump "
         "called it \u201can act of justice.\u201d",
         600, size=19)
    # Right stat box
    d.rectangle([676, 250, 976, 380], fill=NAVY)
    d.text((826, 262), "FIRST SINCE 1961", font=font(SANS_B, 22),
           fill=(255, 255, 255), anchor="mt")
    d.text((826, 292), "65 YEARS", font=font(SERIF_B, 40),
           fill=(255, 214, 90), anchor="mt")
    d.text((826, 344), "13 killed in the 2009 attack",
           font=font(SANS, 16), fill=(220, 220, 220), anchor="mt")

    # ---------- Row 1 (panels 410-668) ----------
    # Bitcoin (left)
    panel(d, 28, 410, 498, 668)
    y = kicker(d, 46, 424, "MARKETS")
    y = headline(d, 46, y, "BITCOIN SINKS BELOW $41,000", 30, 434)
    body(d, 46, y + 6,
         "Lowest since January 2024 as AI and quantum fears hit "
         "encryption. 530,000+ traders liquidated in one day.",
         434, size=18)
    # Mini price chart: drop to $40,833, recovery to ~$43,300
    cx0, cy0, cx1, cy1 = 46, 600, 480, 656
    d.rectangle([cx0, cy0, cx1, cy1], outline=GREY, width=1)
    pts = [(0.00, 53000), (0.14, 51200), (0.28, 49000), (0.42, 46000),
           (0.55, 43200), (0.68, 41200), (0.80, 40833), (0.90, 42000),
           (1.00, 43300)]
    lo, hi = 40000, 54000

    def px(t, v):
        return (cx0 + t * (cx1 - cx0),
                cy1 - (v - lo) / (hi - lo) * (cy1 - cy0))

    for i in range(len(pts) - 1):
        d.line([px(*pts[i]), px(*pts[i + 1])], fill=RED, width=3)
    dot = px(0.80, 40833)
    d.ellipse([dot[0] - 4, dot[1] - 4, dot[0] + 4, dot[1] + 4], fill=RED)
    d.text((dot[0] - 10, dot[1] - 10), "LOW $40,833", font=font(SANS_B, 14),
           fill=RED, anchor="rb")
    end = px(1.00, 43300)
    d.text((end[0] - 4, end[1] - 6), "~$43,300", font=font(SANS_B, 14),
           fill=INK, anchor="rb")

    # Reko Diq (right)
    panel(d, 526, 410, 996, 668)
    y = kicker(d, 544, 424, "PAKISTAN")
    y = headline(d, 544, y, "MINE SIEGE ENDS IN BLOODSHED", 30, 434)
    body(d, 544, y + 6,
         "The siege at Barrick\u2019s Reko Diq mine ended Saturday night: "
         "8 hostages executed \u2014 1 Australian, 2 South Africans, "
         "5 Pakistanis. All 7 attackers killed; 1,000+ staff evacuated.",
         434, size=18)
    d.rectangle([544, 624, 978, 654], fill=STRIP)
    d.text((761, 632), "8 HOSTAGES EXECUTED  \u00b7  7 ATTACKERS KILLED",
           font=font(SANS_B, 17), fill=INK, anchor="mt")

    # ---------- Row 2 (panels 682-940) ----------
    # Beirut (left)
    panel(d, 28, 682, 498, 940)
    y = kicker(d, 46, 696, "LEBANON")
    y = headline(d, 46, y, "HEZBOLLAH VOWS ENDLESS PROTEST", 30, 434)
    body(d, 46, y + 6,
         "Hezbollah leader Naim Qassem vowed open-ended protests as "
         "supporters blocked Beirut roads for a fifth day over an "
         "explosives case. A riot officer was hurt by a grenade.",
         434, size=18)
    d.rectangle([46, 900, 480, 928], fill=STRIP)
    d.text((263, 907), "BEIRUT ROADS BLOCKED \u2014 DAY 5",
           font=font(SANS_B, 17), fill=INK, anchor="mt")

    # Chess (right): headline + board left + score text right
    panel(d, 526, 682, 996, 940)
    y = kicker(d, 544, 696, "TODAY  \u00b7  GENEVA 15:00 CET")
    y = headline(d, 544, y, "GUKESH MUST WIN TODAY", 30, 434)
    bx0, by0, sq = 544, 800, 17
    for r in range(8):
        for c in range(8):
            col = (240, 235, 220) if (r + c) % 2 == 0 else (60, 60, 60)
            d.rectangle([bx0 + c * sq, by0 + r * sq,
                         bx0 + (c + 1) * sq, by0 + (r + 1) * sq], fill=col)
    # White pieces: white disc + ink letter; black pieces: dark disc + gold letter
    pieces = {(7, 4): ("K", True), (7, 3): ("Q", True),
              (0, 4): ("K", False), (0, 3): ("Q", False),
              (6, 4): ("P", True), (1, 4): ("P", False)}
    pf = font(SANS_B, 11)
    for (r, c), (ch, white) in pieces.items():
        cx, cy = bx0 + c * sq + sq / 2, by0 + r * sq + sq / 2
        if white:
            d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6],
                      fill=(255, 255, 255), outline=INK, width=1)
            d.text((cx, cy - 1), ch, font=pf, fill=INK, anchor="mm")
        else:
            d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6],
                      fill=(40, 40, 40), outline=(255, 214, 90), width=1)
            d.text((cx, cy - 1), ch, font=pf, fill=(255, 214, 90),
                   anchor="mm")
    d.text((700, 800), "World Championship", font=font(SANS_B, 18),
           fill=INK)
    d.text((700, 826), "Game 10 \u00b7 today 15:00 CET",
           font=font(SANS, 16), fill=INK)
    d.text((700, 852), "GUKESH (White) trails", font=font(SANS_B, 17),
           fill=INK)
    d.text((700, 878), "SINDAROV  5.5 \u2013 3.5", font=font(SERIF_B, 25),
           fill=RED)
    d.text((700, 912), "5 games left \u00b7 yet to win a game",
           font=font(SANS, 15), fill=GREY)

    # ---------- Footer ----------
    d.rectangle([28, 956, 996, 958], fill=RULE)
    d.text((512, 966),
           "Sources: USA Today \u00b7 CNN \u00b7 AP \u00b7 Reuters \u00b7 "
           "Cryptonews \u00b7 TradingView \u00b7 Chess.com / FIDE",
           font=font(SANS, 15), fill=GREY, anchor="mt")
    d.text((512, 988), "SUNDAY 6 DECEMBER 2026",
           font=font(SANS_B, 15), fill=INK, anchor="mt")

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
