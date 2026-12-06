#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (make.fun news-image-20261206).

Built fresh in this session: reads only the story copy below, draws one
1024x1024 PNG with Pillow, writes entry.png next to this file. The entry
program (main.py) only copies that PNG, so grading needs no fonts.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
GREY = (101, 96, 84)
NAVY = (18, 36, 72)
NAVY_LT = (38, 64, 110)
GOLD = (176, 138, 44)
RED = (172, 32, 32)
WHITE = (255, 255, 255)
CREAM = (233, 224, 203)
SKY = (188, 210, 226)
DUSK = (226, 178, 120)
SAND = (214, 182, 128)
DARK = (32, 32, 36)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, text, x, y, max_w, size, fnt_path=SANS, fill=INK, lead=None):
    fnt = font(fnt_path, size)
    lead = lead or size + 6
    for ln in wrap(d, text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lead
    return y


def head(d, text, x, y, max_w, size, fnt_path=SERIF):
    fnt = font(fnt_path, size)
    y2 = y
    for ln in wrap(d, text, fnt, max_w):
        d.text((x, y2), ln, font=fnt, fill=INK)
        y2 += size + 4
    return y2


def tag(d, x, y, text, color):
    fnt = font(SANS_B, 15)
    tw = d.textlength(text, font=fnt)
    d.rounded_rectangle([x, y, x + tw + 16, y + 24], radius=3, fill=color)
    d.text((x + 8, y + 4), text, font=fnt, fill=WHITE)
    return y + 24


def rule(d, x, y, w, color=INK, width=2):
    d.line([(x, y), (x + w, y)], fill=color, width=width)


# ------------------------------------------------------------------ art
def art_forthood(d, x, y, w, h):
    """Dusk sky over Fort Hood: flag at half-staff, firing squad in line."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 196, 138))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(122, 96, 66))
    d.ellipse([x + w - 110, y + 26, x + w - 34, y + 102], fill=(240, 214, 140))
    # base buildings, dark silhouette
    d.rectangle([x + 18, y + h - 118, x + 190, y + h - 40], fill=(58, 48, 40))
    d.rectangle([x + 210, y + h - 96, x + 330, y + h - 40], fill=(70, 58, 46))
    for i in range(5):
        d.rectangle([x + 34 + i * 30, y + h - 104, x + 48 + i * 30, y + h - 82],
                    fill=(240, 214, 140))
    # flagpole + US flag at half-staff
    px = x + w - 150
    d.rectangle([px, y + 30, px + 5, y + h - 40], fill=(40, 40, 40))
    d.rectangle([px + 5, y + 78, px + 105, y + 118], fill=(178, 52, 52))
    for i in range(3):
        d.rectangle([px + 5, y + 86 + i * 13, px + 105, y + 92 + i * 13],
                    fill=WHITE)
    d.rectangle([px + 5, y + 78, px + 45, y + 100], fill=NAVY)
    # firing squad: seven figures in a line, rifles shouldered
    base = y + h - 40
    for i in range(7):
        sx = x + 380 + i * 30
        d.ellipse([sx, base - 58, sx + 14, base - 44], fill=(30, 30, 34))
        d.rectangle([sx + 1, base - 44, sx + 13, base], fill=(30, 30, 34))
        d.line([(sx + 12, base - 40), (sx + 26, base - 52)],
               fill=(30, 30, 34), width=3)
    d.rectangle([x, y + h - 40, x + w, y + h - 36], fill=(58, 48, 40))


def art_mine(d, x, y, w, h):
    """Desert copper mine at dusk: headframe, trucks, rescue helicopter."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 196, 148))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(178, 138, 84))
    d.ellipse([x + w - 92, y + 20, x + w - 28, y + 84], fill=(244, 226, 180))
    # headframe tower
    hx = x + 40
    d.polygon([(hx, y + h - 30), (hx + 26, y + 30), (hx + 66, y + 30),
               (hx + 92, y + h - 30)], fill=(96, 74, 48))
    d.rectangle([hx + 34, y + 22, hx + 58, y + 52], fill=(96, 74, 48))
    d.line([(hx + 8, y + h - 30), (hx + 84, y + 30)], fill=(70, 52, 32),
           width=3)
    d.line([(hx + 84, y + h - 30), (hx + 8, y + 30)], fill=(70, 52, 32),
           width=3)
    # distant hills
    d.polygon([(x + 180, y + h), (x + 300, y + h - 70), (x + 430, y + h)],
              fill=(160, 122, 72))
    # trucks
    for tx in (x + 250, x + 330):
        d.rectangle([tx, y + h - 52, tx + 56, y + h - 30], fill=(60, 52, 40))
        d.rectangle([tx + 40, y + h - 66, tx + 56, y + h - 52],
                    fill=(60, 52, 40))
        d.ellipse([tx + 8, y + h - 32, tx + 22, y + h - 18], fill=(30, 30, 30))
        d.ellipse([tx + 36, y + h - 32, tx + 50, y + h - 18], fill=(30, 30, 30))
    # helicopter
    cx, cy = x + w - 150, y + 60
    d.ellipse([cx, cy, cx + 66, cy + 20], fill=(52, 52, 56))
    d.rectangle([cx + 56, cy + 8, cx + 96, cy + 13], fill=(52, 52, 56))
    d.line([(cx + 10, cy - 8), (cx + 56, cy - 8)], fill=(52, 52, 56), width=3)
    d.line([(cx + 33, cy - 18), (cx + 33, cy + 2)], fill=(52, 52, 56), width=3)


def art_bitcoin(d, x, y, w, h):
    """Dark chart panel: bitcoin's plunge to its lowest since Jan 2024."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 34))
    for i in range(1, 3):
        gy = y + i * h // 3
        d.line([(x + 14, gy), (x + w - 14, gy)], fill=(44, 54, 72), width=1)
    pts = [(x + 18, y + 14), (x + 84, y + 24), (x + 150, y + 20),
           (x + 216, y + 38), (x + 282, y + 48), (x + 348, y + 60),
           (x + 414, y + 70), (x + w - 18, y + 76)]
    d.line(pts, fill=(226, 62, 62), width=4, joint="curve")
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(240, 120, 120))
    d.text((x + 16, y + h - 44), "$40,833", font=font(SANS_B, 30),
           fill=WHITE)
    d.text((x + 16, y + h - 14), "LOWEST SINCE JAN 2024",
           font=font(SANS_B, 11), fill=(226, 120, 120))
    d.text((x + w - 96, y + 10), "-13.8%", font=font(SANS_B, 22),
           fill=(226, 62, 62))


def art_beirut(d, x, y, w, h):
    """Beirut street: blocked road, burning tyres, smoke over rooftops."""
    ground = y + h - 22
    d.rectangle([x, y, x + w, y + h], fill=(196, 202, 210))
    d.rectangle([x, ground, x + w, y + h], fill=(96, 90, 84))
    # rooftops (tops stay inside the panel)
    for bx, bw, bh in [(0, 130, 44), (140, 110, 56), (260, 140, 38),
                       (410, 120, 50)]:
        d.rectangle([x + bx, ground - bh, x + bx + bw, ground],
                    fill=(74, 70, 66))
        for wy in range(3):
            d.rectangle([x + bx + 16 + wy * 36, ground - bh + 12,
                         x + bx + 30 + wy * 36, ground - bh + 26],
                        fill=(240, 214, 140))
    # smoke plume
    for sx, sy, sr in [(150, 22, 12), (172, 12, 15), (196, 22, 12),
                       (216, 12, 13)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(120, 118, 114))
    # tyre fire
    fx = x + 120
    d.ellipse([fx, ground - 16, fx + 56, ground + 2], fill=(30, 28, 26))
    d.polygon([(fx + 10, ground - 12), (fx + 22, ground - 38),
               (fx + 34, ground - 12)], fill=(224, 120, 40))
    d.polygon([(fx + 30, ground - 12), (fx + 42, ground - 32),
               (fx + 52, ground - 12)], fill=(240, 180, 60))
    # crowd silhouettes
    for i in range(6):
        sx = x + 260 + i * 44
        d.ellipse([sx, ground - 34, sx + 14, ground - 20], fill=(40, 38, 36))
        d.rectangle([sx + 1, ground - 20, sx + 13, ground],
                    fill=(40, 38, 36))
    # roadblock barrier
    d.rectangle([x + w - 120, ground - 26, x + w - 30, ground - 8],
                fill=(200, 90, 40))
    d.rectangle([x + w - 120, ground - 26, x + w - 30, ground - 17],
                fill=WHITE)


def art_chess(d, x, y, w, h):
    """Small board: white to move, Gukesh must win Game 10 today."""
    sq = w // 4
    for r in range(4):
        for c in range(4):
            fill = CREAM if (r + c) % 2 == 0 else NAVY
            d.rectangle([x + c * sq, y + r * sq, x + (c + 1) * sq,
                         y + (r + 1) * sq], fill=fill)
    # a few pieces as circles with letters
    pieces = [(0, 0, "K", WHITE), (3, 0, "k", INK), (1, 1, "Q", WHITE),
              (2, 2, "N", INK), (1, 3, "P", WHITE)]
    for c, r, letter, col in pieces:
        cx, cy = x + c * sq + sq // 2, y + r * sq + sq // 2
        d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=col,
                  outline=GOLD, width=2)
        fnt = font(SANS_B, 18)
        tw = d.textlength(letter, font=fnt)
        d.text((cx - tw / 2, cy - 11), letter, font=fnt,
               fill=INK if col == WHITE else WHITE)


# ------------------------------------------------------------------ page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    title = "THE DAILY WORLD"
    fnt = font(SERIF, 62)
    tw = d.textlength(title, font=fnt)
    d.text(((W - tw) / 2, 16), title, font=fnt, fill=WHITE)
    sub = "SUNDAY, 6 DECEMBER 2026  ·  THE WORLD'S NEWS IN ONE IMAGE"
    fnt2 = font(SANS_B, 17)
    tw2 = d.textlength(sub, font=fnt2)
    d.text(((W - tw2) / 2, 86), sub, font=fnt2, fill=(214, 190, 120))

    # ---- lead: Fort Hood (art left, text right)
    ly = 136
    art_w, art_h = 590, 260
    art_forthood(d, M, ly, art_w, art_h)
    tx = M + art_w + 20
    tw_ = W - M - tx
    y = tag(d, tx, ly + 2, "UNITED STATES — LEAD", RED)
    y = head(d, "FIRING SQUAD AT FORT HOOD", tx, y + 10, tw_, 34)
    y = para(d, "Nidal Hasan, the former Army major who killed 13 people "
                "in the 2009 Fort Hood shooting, was executed by a "
                "14-soldier firing squad on Saturday afternoon.",
             tx, y + 8, tw_, 16)
    y = para(d, "Pronounced dead at 1:17 p.m. — the US military's first "
                "execution since 1961. President Trump called it "
                "\"an act of justice\".",
             tx, y + 6, tw_, 16)
    rule(d, M, 472, W - 2 * M, color=GREY, width=1)

    # ---- middle row: Pakistan (left) + Bitcoin (right)
    my = 488
    col_w = (W - 2 * M - 20) // 2
    # Pakistan
    py = my
    py = tag(d, M, py, "PAKISTAN", NAVY_LT)
    py = head(d, "SIEGE ENDS AT REKO DIQ", M, py + 8, col_w, 26)
    art_mine(d, M, py + 6, col_w, 100)
    py = para(d, "Gunmen stormed Barrick's copper-gold mine, taking about "
                 "30 workers hostage. The siege ended Saturday night: "
                 "eight hostages executed — one Australian, two South "
                 "Africans, five Pakistanis — and all seven gunmen killed.",
            M, py + 112, col_w, 15)
    # Bitcoin
    bx = M + col_w + 20
    by = my
    by = tag(d, bx, by, "MARKETS", RED)
    by = head(d, "BITCOIN'S QUANTUM PLUNGE", bx, by + 8, col_w, 26)
    art_bitcoin(d, bx, by + 6, col_w, 100)
    by = para(d, "Bitcoin crashed below $41,000 on Saturday — its lowest "
                 "since January 2024 — as fears that AI and quantum "
                 "computing could one day break its encryption sparked "
                 "panic selling. Over 530,000 traders were liquidated.",
            bx, by + 112, col_w, 15)
    rule(d, M, 758, W - 2 * M, color=GREY, width=1)

    # ---- bottom row: Beirut (left) + Chess (right)
    byy = 774
    bw_ = 600
    y = tag(d, M, byy, "LEBANON", NAVY_LT)
    y = head(d, "BEIRUT: PROTESTS WITHOUT END", M, y + 8, bw_, 24)
    art_beirut(d, M, y + 6, bw_, 80)
    y = para(d, "Hezbollah chief Naim Qassem vowed open-ended protests as "
                "supporters blocked Beirut's roads for a fifth day over a "
                "court case on the group's explosives. Riot police were "
                "wounded by a grenade.",
            M, y + 92, bw_, 15)
    # chess column
    cx = M + bw_ + 20
    cw_ = W - M - cx
    y2 = tag(d, cx, byy, "CHESS — TODAY", GOLD)
    y2 = head(d, "GAME 10: GUKESH MUST WIN", cx, y2 + 8, cw_, 22)
    art_chess(d, cx, y2 + 6, 110, 110)
    tx2 = cx + 124
    y2 = para(d, "Gukesh trails Sindarov 3.5–5.5 with five games left. "
                 "With White in Geneva at 3 p.m. today, the champion "
                 "must win — he has yet to win a game.",
            tx2, y2 + 10, cw_ - 124, 14)

    # footer
    rule(d, M, 1004, W - 2 * M, color=GREY, width=1)
    d.text((M, 1010), "Sources: USA Today · CNN · Reuters · AP · Cryptonews — "
                      "all stories verified 6 Dec 2026",
           font=font(SANS, 10), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
