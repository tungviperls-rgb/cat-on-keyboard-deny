#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

One-frame picture bounty entry: a big orange tabby sprawled across a
keyboard, caught mid-crime. Wide innocent eyes, one paw raised in a
"who, me?" shrug, the other paw still planted on a glowing depressed
key, a tilted halo overhead, and the monitor behind it showing pages
of gibberish plus the twist: EMAIL SENT! TO: EVERYONE (482).

Pure standard library. Drawn on a 2048x2048 canvas with the bundled
stdlib_draw toolkit, downsampled to a 1024x1024 PNG at /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stdlib_draw as sd

W = H = 2048

# ---------------------------------------------------------------- palette
WALL_TOP = (26, 44, 68)
WALL_BOT = (44, 74, 96)
DESK_TOP = (146, 96, 58)
DESK_BOT = (104, 64, 38)
BEZEL = (30, 34, 44)
SCREEN = (214, 240, 244)
SCREEN_BAR = (140, 196, 210)
INK = (38, 74, 92)
POPUP = (255, 252, 244)
ALERT = (206, 52, 44)
KEY_BASE = (44, 50, 66)
KEY_TOP = (238, 240, 246)
KEY_SIDE = (176, 184, 200)
KEY_GLOW = (255, 176, 64)
FUR = (244, 150, 62)
FUR_LIGHT = (252, 186, 104)
FUR_DARK = (198, 104, 36)
STRIPE = (176, 84, 28)
CREAM = (255, 240, 220)
PINK = (246, 150, 160)
PINK_DARK = (226, 108, 124)
EYE_GREEN = (64, 168, 96)
DARK = (40, 28, 24)
GOLD = (255, 206, 84)
WHITE = (255, 255, 255)

# ------------------------------------------------------- tiny 5x7 bitmap font
_FONT = {
    "A": ".###.#...##...#######...##...##...#",
    "B": "####.#...##...#####.#...##...#####.",
    "C": ".####" "#...." "#...." "#...." "#...." "#...." ".####",
    "D": "###..#..#.#...##...##...##..#.###..",
    "E": "######....#....####.#....#....#####",
    "F": "######....#....####.#....#....#....",
    "G": ".###." "#...." "#...." "#.###" "#...#" "#...#" ".###.",
    "H": "#...##...##...#######...##...##...#",
    "I": ".###." "..#.." "..#.." "..#.." "..#.." "..#.." ".###.",
    "J": "..###" "...#." "...#." "...#." "...#." "#..#." ".##..",
    "K": "#...##..#.#.#..##...#.#..#..#.#...#",
    "L": "#....#....#....#....#....#....#####",
    "M": "#...###.###.#.##.#.##...##...##...#",
    "N": "#...#" "##..#" "#.#.#" "#..##" "#...#" "#...#" "#...#",
    "O": ".###.#...##...##...##...##...#.###.",
    "P": "####.#...##...#####.#....#....#....",
    "Q": ".###.#...##...##...##.#.##..#..##.#",
    "R": "####.#...##...#####.#.#..#..#.#...#",
    "S": ".####" "#...." "#...." ".###." "....#" "....#" "####.",
    "T": "#####..#....#....#....#....#....#..",
    "U": "#...##...##...##...##...##...#.###.",
    "V": "#...##...##...##...##...#.#.#...#..",
    "W": "#...##...##...##.#.##.#.###.###...#",
    "X": "#...#.#.#...#....#....#...#.#.#...#",
    "Y": "#...##...#.#.#...#....#....#....#..",
    "Z": "#####" "....#" "...#." "..#.." ".#..." "#...." "#####",
    "0": ".###." "#..##" "#.#.#" "##..#" "#...#" "#...#" ".###.",
    "1": "..#.." ".##.." "..#.." "..#.." "..#.." "..#.." ".###.",
    "2": ".###." "#...#" "....#" "...#." "..#.." ".#..." "#####",
    "3": "#####" "...#." "..#.." "...##" "....#" "#...#" ".###.",
    "4": "...#." "..##." ".#.#." "#..#." "#####" "...#." "...#.",
    "5": "#####" "#...." "####." "....#" "....#" "#...#" ".###.",
    "6": "..#.." ".#..." "#...." "####." "#...#" "#...#" ".###.",
    "7": "#####" "....#" "...#." "..#.." "..#.." "..#.." "..#..",
    "8": ".###.#...##...#.###.#...##...#.###.",
    "9": ".###.#...##...#.####.....#....#..#.",
    "!": "..#....#....#....#....#.........#..",
    ":": "....." "..#.." "..#.." "....." "..#.." "..#.." ".....",
    ";": "....." "..#.." "..#.." "....." "..#.." "..#.." ".#...",
    ".": "................................#..",
    ",": "..............................#.#..",
    "(": "...#...#....#....#....#.....#.....#",
    ")": ".#..." "..#.." "...#." "...#." "...#." "..#.." ".#...",
    "'": "..#.." "..#.." ".#..." "....." "....." "....." ".....",
    "?": ".###." "#...#" "....#" "...#." "..#.." "....." "..#..",
    "-": "....." "....." "....." "#####" "....." "....." ".....",
    "/": "....#" "....#" "...#." "..#.." ".#..." "#...." "#....",
    " ": "...................................",
}


def text(cv, x, y, s, scale, color):
    """Draw uppercase bitmap text; returns the x just past the string."""
    cx = x
    for ch in s.upper():
        glyph = _FONT.get(ch, _FONT[" "])
        for row in range(7):
            for col in range(5):
                if glyph[row * 5 + col] == "#":
                    cv.rect(cx + col * scale, y + row * scale,
                            cx + (col + 1) * scale - 1,
                            y + (row + 1) * scale - 1, color)
        cx += 6 * scale
    return cx


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def desk_base(y):
    """Desk gradient colour at row y (base for soft shadows)."""
    return sd.vgrad_color([(0.0, DESK_TOP), (1.0, DESK_BOT)], y, 1330, H)


# ------------------------------------------------------------------- room
def draw_room(cv):
    sd.vgrad(cv, 0, 0, W, 1360, [(0.0, WALL_TOP), (1.0, WALL_BOT)])
    # warm lamp glow pooling on the right wall
    sd.radial_glow(cv, 1830, 430, 560, 480,
                   sd.mix(WALL_BOT, (255, 196, 110), 0.32),
                   lambda y: sd.vgrad_color([(0.0, WALL_TOP), (1.0, WALL_BOT)],
                                            y, 0, 1360),
                   inner=0.1, outer=1.0)
    # wallpaper pin-dots for texture
    rng = sd.LCG(41)
    for _ in range(1700):
        x = rng.randint(10, W - 10)
        y = rng.randint(10, 1340)
        cv.ellipse(x, y, 3, 3, sd.mix(WALL_BOT, WHITE, 0.16))
    # string lights sagging across the top
    for strand, (y0, sag) in enumerate(((70, 150), (150, 110))):
        pts = []
        for i in range(41):
            t = i / 40
            x = int(30 + t * (W - 60))
            y = int(y0 + sag * 4 * t * (1 - t))
            pts.append((x, y))
        for a, b in zip(pts, pts[1:]):
            cv.thick_line(a[0], a[1], b[0], b[1], (18, 26, 38), 5)
        bulb_cols = [(255, 206, 110), (255, 150, 130), (150, 230, 200),
                     (160, 200, 255), (255, 180, 220)]
        for i in range(1, 20):
            x, y = pts[i * 2]
            col = bulb_cols[(i + strand * 2) % len(bulb_cols)]
            cv.thick_line(x, y, x, y + 26, (18, 26, 38), 5)
            cv.ellipse(x, y + 48, 26, 32, sd.mix(WALL_TOP, col, 0.4))
            cv.ellipse(x, y + 48, 17, 22, col)
            cv.ellipse(x - 5, y + 40, 6, 8, WHITE)
    # framed picture, top right: a very smug fish
    cv.rounded_rect(1560, 300, 1960, 640, 18, (92, 58, 34))
    cv.rounded_rect(1592, 332, 1928, 608, 10, (222, 238, 240))
    sd.vgrad(cv, 1592, 332, 1928, 608, [(0.0, (170, 220, 235)),
                                        (1.0, (110, 180, 210))])
    cv.ellipse(1750, 470, 120, 62, (250, 160, 70))
    cv.polygon([(1858, 470), (1916, 416), (1916, 524)], (250, 160, 70))
    cv.ellipse(1696, 452, 13, 13, DARK)
    cv.arc(1668, 486, 26, 20, 300, 60, DARK, 7)
    for bx, by in ((1650, 400), (1700, 368), (1810, 392)):
        cv.ellipse(bx, by, 15, 15, WHITE, outline=(140, 190, 210), ow=4)
    # shelf with books + plant, mid right
    cv.rect(1580, 880, 2010, 912, (92, 58, 34))
    cv.rect(1580, 912, 2010, 928, (70, 42, 24))
    book_cols = [(196, 74, 64), (64, 130, 170), (240, 190, 80),
                 (96, 170, 110), (150, 96, 180)]
    bx = 1610
    for i, col in enumerate(book_cols):
        bh = 168 - (i % 3) * 22
        cv.rounded_rect(bx, 880 - bh, bx + 52, 880, 6, col)
        cv.rect(bx + 8, 880 - bh + 22, bx + 44, 880 - bh + 40,
                sd.tint(col, 0.45))
        bx += 62
    # plant pot
    cv.polygon([(1908, 880), (1988, 880), (1972, 790), (1924, 790)],
               (196, 96, 64))
    cv.rect(1916, 772, 1980, 796, (214, 116, 78))
    rng = sd.LCG(7)
    for i in range(16):
        ang = -90 + (i - 8) * 11
        ex = int(1948 + 120 * sd.math.cos(sd.math.radians(ang)))
        ey = int(778 + 150 * sd.math.sin(sd.math.radians(ang)))
        cv.thick_line(1948, 778, ex, ey, (58, 140, 78), 9)
        cv.ellipse(ex, ey, 26, 15, (84, 176, 102))


# ---------------------------------------------------------------- monitor
GIBBERISH = [
    "ASDFGHJKL;QWERTYUIOP",
    "ZXCVBNM,,,,....////",
    "QWERTY ASDF ZXCV 1234",
    "JJJJJJJJJJJJJJJJJJJJ",
    "ASDASDASD FGHFGHFGH",
    "POIUYTREWQ LKJHGFDS",
    "11111111111111111111",
    "MNBVCXZ LKJHGFDSA POI",
    "ASDF ASDF ASDF ASDF A",
    "QAZWSXEDCRFVTGBYHNUJ",
]


def draw_monitor(cv):
    # stand behind the desk line
    cv.polygon([(430, 1010), (600, 1010), (660, 1360), (370, 1360)], BEZEL)
    cv.ellipse(515, 1362, 230, 34, sd.shade(BEZEL, 0.25))
    # bezel + screen
    cv.rounded_rect(60, 220, 990, 1030, 36, BEZEL)
    cv.rounded_rect(92, 252, 958, 962, 20, SCREEN)
    sd.vgrad(cv, 92, 252, 958, 962, [(0.0, (232, 248, 250)),
                                     (1.0, (196, 230, 238))])
    # title bar with traffic lights
    cv.rounded_rect(92, 252, 958, 330, 20, SCREEN_BAR)
    cv.rect(92, 306, 958, 330, SCREEN_BAR)
    for i, col in enumerate(((240, 96, 84), (250, 196, 80), (110, 200, 120))):
        cv.ellipse(140 + i * 56, 291, 17, 17, col)
    text(cv, 330, 272, "MAIL - DRAFT", 4, (40, 84, 104))
    # gibberish lines the cat just typed (kept left, clear of the head)
    y = 356
    for i, line in enumerate(GIBBERISH[:4]):
        col = INK if i % 3 else sd.mix(INK, ALERT, 0.35)
        text(cv, 126, y, line[:17], 4, col)
        y += 46
    # THE TWIST: popup card, email already sent to everyone
    cv.rounded_rect(163, 568, 803, 872, 28, sd.mix(SCREEN, INK, 0.28))
    cv.rounded_rect(145, 548, 785, 852, 28, POPUP, outline=ALERT, ow=10)
    # envelope icon
    cv.rounded_rect(196, 592, 320, 680, 10, (255, 224, 150),
                    outline=(214, 150, 60), ow=6)
    cv.polygon([(196, 596), (320, 596), (258, 660)], (255, 240, 196))
    cv.thick_line(196, 596, 258, 660, (214, 150, 60), 6)
    cv.thick_line(320, 596, 258, 660, (214, 150, 60), 6)
    # big red check badge
    cv.ellipse(716, 606, 48, 48, ALERT)
    cv.thick_line(688, 606, 708, 628, WHITE, 14)
    cv.thick_line(708, 628, 746, 582, WHITE, 14)
    msg = "EMAIL SENT!"
    text(cv, 465 - text_width(msg, 8) // 2, 700, msg, 8, ALERT)
    sub = "TO: EVERYONE (482)"
    text(cv, 465 - text_width(sub, 5) // 2, 782, sub, 5, INK)
    # two more gibberish lines under the popup + cursor block
    text(cv, 126, 880, GIBBERISH[4][:17], 4, INK)
    cv.rect(126, 926, 156, 958, INK)
    # sticky notes stuck on the bezel
    for (x, y, col, tilt) in ((36, 600, (255, 226, 110), -6),
                              (104, 876, (255, 180, 200), 5)):
        cv.rounded_rect(x, y, x + 132, y + 132, 8, col)
        cv.rect(x, y, x + 132, y + 26, sd.shade(col, 0.12))
        for i in range(3):
            cv.rect(x + 18, y + 48 + i * 28, x + 112 - i * 18,
                    y + 58 + i * 28, sd.shade(col, 0.38))
    # power LED
    cv.ellipse(515, 996, 9, 9, (120, 240, 160))


# ------------------------------------------------------------------- desk
def draw_desk(cv):
    sd.vgrad(cv, 0, 1330, W, H, [(0.0, DESK_TOP), (1.0, DESK_BOT)])
    cv.rect(0, 1330, W, 1352, sd.tint(DESK_TOP, 0.25))
    # wood grain streaks
    rng = sd.LCG(23)
    for _ in range(130):
        y = rng.randint(1370, H - 16)
        x = rng.randint(0, W - 420)
        ln = rng.randint(140, 420)
        col = sd.mix(DESK_BOT, DESK_TOP, rng.rand())
        cv.thick_line(x, y, x + ln, y + rng.randint(-7, 7),
                      sd.shade(col, 0.13), rng.randint(3, 7))
    for _ in range(26):  # knots
        x, y = rng.randint(40, W - 40), rng.randint(1400, H - 40)
        cv.ellipse(x, y, rng.randint(12, 30), rng.randint(6, 13),
                   sd.shade(DESK_BOT, 0.2))
    # scattered papers, left foreground
    for (x, y, ang) in ((120, 1560, -8), (210, 1660, 6)):
        sd.soft_shadow(cv, x + 190, y + 130, 210, 140, 12, 16,
                       (70, 42, 22), 0.4, desk_base)
        cv.rounded_rect(x, y, x + 380, y + 260, 10, (250, 248, 240))
        for i in range(6):
            wln = 300 - (i % 3) * 60
            cv.rect(x + 34, y + 40 + i * 34, x + 34 + wln, y + 52 + i * 34,
                    (168, 178, 196))
        cv.ellipse(x + 316, y + 206, 34, 26, (196, 74, 64))  # coffee ring
        cv.ellipse(x + 316, y + 206, 26, 19, (250, 248, 240))
    # mug with steam, far left
    sd.soft_shadow(cv, 250, 1478, 110, 26, 10, 12, (70, 42, 22), 0.45,
                   desk_base)
    cv.rounded_rect(168, 1338, 322, 1476, 22, (64, 150, 170))
    cv.rounded_rect(168, 1338, 322, 1384, 22, (92, 182, 200))
    cv.ellipse(245, 1362, 66, 20, (96, 58, 36))          # coffee surface
    cv.arc(348, 1406, 44, 52, -80, 80, (64, 150, 170), 26)
    cv.ellipse(245, 1430, 30, 24, WHITE)                  # paw print decal
    for dx, dy in ((-38, -26), (-13, -36), (13, -36), (38, -26)):
        cv.ellipse(245 + dx, 1430 + dy, 11, 14, WHITE)
    for sx in (212, 262):
        sd.bezier(cv, (sx, 1310), (sx - 34, 1240), (sx + 34, 1180),
                  (sx, 1106), (226, 240, 246), 13, steps=28)
    # pencil cup, right edge
    sd.soft_shadow(cv, 1936, 1510, 96, 24, 10, 12, (70, 42, 22), 0.45,
                   desk_base)
    for (x, col, lean) in ((1896, (240, 190, 80), -26), (1932, (196, 74, 64), 4),
                           (1968, (64, 130, 170), 30)):
        cv.thick_line(x, 1400, x + lean, 1226, col, 17)
        cv.polygon([(x + lean - 10, 1232), (x + lean + 10, 1232),
                    (x + lean, 1196)], (244, 220, 180))
        cv.ellipse(x + lean, 1202, 5, 8, DARK)
    cv.polygon([(1868, 1510), (2004, 1510), (1988, 1380), (1884, 1380)],
               (150, 96, 180))
    cv.rect(1880, 1380, 1992, 1412, (172, 122, 204))
    # mouse + cord, right foreground
    sd.bezier(cv, (1860, 1700), (1760, 1580), (1900, 1500), (1810, 1408),
              (36, 40, 52), 9, steps=30)
    sd.soft_shadow(cv, 1878, 1810, 118, 92, 12, 16, (70, 42, 22), 0.45,
                   desk_base)
    cv.grad_ellipse(1878, 1796, 104, 138, (250, 250, 252), (196, 202, 216))
    cv.thick_line(1878, 1668, 1878, 1760, (170, 178, 194), 7)
    cv.rounded_rect(1864, 1706, 1892, 1752, 12, (150, 160, 180))


# --------------------------------------------------------------- keyboard
# Perspective rows: (y_top, key_h, x_left, x_right, n_keys)
KB_ROWS = [
    (1496, 76, 470, 1850, 13),
    (1586, 90, 430, 1890, 13),
    (1690, 106, 386, 1934, 12),
    (1810, 124, 338, 1982, 11),
]
PRESSED = (2, 8)  # (row, col) key under the planted paw: depressed + glowing


def key_rect(row, col):
    y, kh, x0, x1, n = KB_ROWS[row]
    kw = (x1 - x0) / n
    return (int(x0 + col * kw + 7), y, int(x0 + (col + 1) * kw - 7), y + kh)


def draw_keyboard(cv):
    # cat's shadow pool on the desk, under the keyboard slab
    cv.ellipse(1240, 1580, 640, 150, sd.mix(DESK_TOP, (60, 36, 18), 0.4))
    # base: trapezoid slab
    cv.polygon([(430, 1464), (1890, 1464), (2040, 1996), (280, 1996)],
               KEY_BASE)
    cv.polygon([(430, 1464), (1890, 1464), (1920, 1524), (400, 1524)],
               sd.tint(KEY_BASE, 0.16))
    cv.polygon([(280, 1996), (2040, 1996), (2040, 2036), (280, 2036)],
               sd.shade(KEY_BASE, 0.3))
    letters = "QWERTYUIOPASDFGHJKLZXCVBNM1234567890"
    li = 0
    for r, (y, kh, x0, x1, n) in enumerate(KB_ROWS):
        for c in range(n):
            kx0, ky0, kx1, ky1 = key_rect(r, c)
            if (r, c) == PRESSED:
                continue  # drawn later, sunken under the paw
            cv.rounded_rect(kx0, ky0 + 9, kx1, ky1 + 9, 13, KEY_SIDE)
            cv.rounded_rect(kx0, ky0, kx1, ky1, 13, KEY_TOP)
            cv.rounded_rect(kx0 + 8, ky0 + 7, kx1 - 8, ky0 + 24, 8, WHITE)
            ch = letters[li % len(letters)]
            li += 1
            scale = 3 if r < 2 else 4
            text(cv, int((kx0 + kx1) / 2 - text_width(ch, scale) / 2),
                 int(ky0 + kh * 0.34), ch, scale, (110, 122, 146))
    # spacebar row
    cv.rounded_rect(700, 1958, 1620, 1992, 16, KEY_SIDE)
    cv.rounded_rect(700, 1948, 1620, 1982, 16, KEY_TOP)
    for kx in (420, 560, 1680, 1820):
        cv.rounded_rect(kx, 1958, kx + 110, 1992, 14, KEY_SIDE)
        cv.rounded_rect(kx, 1948, kx + 110, 1982, 14, KEY_TOP)
    # the pressed key: sunken, glowing amber, cracks of light around it
    kx0, ky0, kx1, ky1 = key_rect(*PRESSED)
    sd.radial_glow(cv, (kx0 + kx1) // 2, (ky0 + ky1) // 2, 250, 180,
                   sd.mix(KEY_TOP, KEY_GLOW, 0.8), lambda yy: KEY_TOP,
                   inner=0.2, outer=1.0)
    cv.rounded_rect(kx0, ky0 + 16, kx1, ky1 + 16, 13, sd.shade(KEY_GLOW, 0.25))
    cv.rounded_rect(kx0, ky0 + 14, kx1, ky1 + 8, 13, KEY_GLOW)
    text(cv, int((kx0 + kx1) / 2 - text_width("!", 5) / 2),
         int(ky0 + 34), "!", 5, (146, 74, 10))
    # two keycaps popped off and flying, with motion arcs
    for (fx, fy, ch, ang) in ((306, 1226, "Z", -18), (1952, 1210, "Q", 14)):
        for rr in (86, 118):
            cv.arc(fx, fy + 30, rr, rr - 26, 205, 320, (255, 220, 160), 8)
        cv.rounded_rect(fx - 56, fy - 40, fx + 56, fy + 62, 16, KEY_SIDE)
        cv.rounded_rect(fx - 56, fy - 52, fx + 56, fy + 50, 16, KEY_TOP)
        text(cv, fx - text_width(ch, 6) // 2, fy - 30, ch, 6, ALERT)


# -------------------------------------------------------------------- cat
HEAD = (1340, 705, 465, 425)  # cx, cy, rx, ry


def draw_tail(cv):
    # tail curls from behind the body around the front of the keyboard,
    # tip resting innocently by the spacebar
    pts = [(1820, 1180), (1970, 1360), (1990, 1580), (1890, 1800),
           (1720, 1916), (1580, 1944)]
    for a, b in zip(pts, pts[1:]):
        cv.thick_line(a[0], a[1], b[0], b[1], FUR_DARK, 118)
    for a, b in zip(pts, pts[1:]):
        cv.thick_line(a[0], a[1] - 12, b[0], b[1] - 12, FUR, 92)
    for (x, y) in ((1952, 1460), (1972, 1640), (1836, 1846), (1668, 1928)):
        cv.thick_line(x - 34, y - 40, x + 30, y + 44, STRIPE, 30)
    cv.ellipse(1566, 1944, 66, 52, CREAM)  # cream tail tip


def draw_body(cv):
    # sprawled loaf body sitting right on the back rows of keys
    cv.grad_ellipse(1280, 1215, 566, 318, FUR_LIGHT, FUR_DARK)
    # haunches
    cv.grad_ellipse(810, 1330, 240, 210, FUR, FUR_DARK)
    cv.grad_ellipse(1750, 1330, 240, 210, FUR, FUR_DARK)
    # cream chest bib
    cv.grad_ellipse(1280, 1230, 292, 288, CREAM, (244, 214, 178))
    # body tabby stripes
    for (x, y, ln, ang) in ((860, 1090, 150, 24), (940, 1020, 160, 14),
                            (1680, 1024, 160, -14), (1760, 1100, 150, -24),
                            (790, 1230, 140, 40), (1800, 1230, 140, -40)):
        dx = int(ln * sd.math.sin(sd.math.radians(ang)))
        cv.thick_line(x, y, x + dx, y + ln, STRIPE, 34)
    # hind paws poking out at the front corners of the loaf, on the keys
    for px in (756, 1814):
        cv.grad_ellipse(px, 1536, 132, 84, FUR_LIGHT, FUR)
        for tx in (-62, -21, 21, 62):
            cv.thick_line(px + tx, 1482, px + tx, 1536, FUR_DARK, 9)
    sd.fur_tufts(cv, 1280, 1215, 566, 318, [FUR, FUR_LIGHT], 90, 44, seed=5)
    sd.speckle(cv, 740, 920, 1830, 1520, 800,
               [FUR_LIGHT, FUR, sd.tint(FUR, 0.3)], seed=31, rmin=2, rmax=5)


def draw_planted_paw(cv):
    # front leg reaching down, paw STILL planted on the glowing key
    cv.thick_line(1426, 1260, 1492, 1666, FUR_DARK, 196)
    cv.thick_line(1416, 1250, 1482, 1656, FUR, 168)
    for (x, y) in ((1444, 1360), (1470, 1480)):
        cv.thick_line(x - 66, y, x + 66, y + 26, STRIPE, 28)
    # big paw squashing the key flat
    cv.grad_ellipse(1492, 1740, 168, 118, FUR_LIGHT, FUR)
    cv.ellipse(1492, 1780, 150, 76, sd.mix(FUR, CREAM, 0.45))
    for tx in (-96, -34, 34, 96):  # toe separations
        cv.thick_line(1492 + tx, 1660, 1492 + tx, 1730, FUR_DARK, 11)
    for tx in (-96, -34, 34, 96):  # toe beans peeking at the front edge
        cv.ellipse(1492 + tx, 1820, 30, 22, PINK)
    sd.fur_tufts(cv, 1492, 1740, 168, 118, [FUR, FUR_LIGHT], 34, 34, seed=9)


def draw_raised_paw(cv):
    # the other front paw raised beside the head: "who, me?" shrug,
    # pink pad facing the viewer
    cv.thick_line(980, 1190, 730, 1090, FUR_DARK, 178)
    cv.thick_line(970, 1180, 722, 1082, FUR, 152)
    cv.thick_line(822, 1122, 896, 1062, STRIPE, 26)
    cv.grad_ellipse(672, 1035, 138, 158, FUR_LIGHT, FUR)
    cv.ellipse(672, 1069, 74, 62, PINK)                    # main pad
    cv.ellipse(672, 1069, 50, 40, PINK_DARK)
    for (dx, dy) in ((-84, -74), (-30, -104), (30, -104), (84, -74)):
        cv.ellipse(672 + dx, 1035 + dy, 30, 38, PINK)      # toe beans
        cv.ellipse(672 + dx, 1035 + dy, 18, 24, PINK_DARK)
    sd.fur_tufts(cv, 672, 1035, 138, 158, [FUR, FUR_LIGHT], 30, 32, seed=13)


def draw_head(cv):
    cx, cy, rx, ry = HEAD
    # ears (behind head), one flopped in embarrassment
    cv.polygon([(cx - 420, cy - 240), (cx - 470, cy - 560), (cx - 150, cy - 390)],
               FUR)
    cv.polygon([(cx - 396, cy - 292), (cx - 428, cy - 492), (cx - 196, cy - 378)],
               PINK)
    cv.polygon([(cx + 420, cy - 240), (cx + 500, cy - 470), (cx + 150, cy - 390)],
               FUR)
    cv.polygon([(cx + 396, cy - 292), (cx + 452, cy - 420), (cx + 196, cy - 378)],
               PINK)
    cv.polygon([(cx + 500, cy - 470), (cx + 560, cy - 350), (cx + 420, cy - 330)],
               FUR_DARK)  # flopped ear tip
    # head with cheek fluff
    cv.grad_ellipse(cx, cy, rx, ry, FUR_LIGHT, FUR)
    cv.ellipse(cx - 400, cy + 190, 150, 190, FUR)
    cv.ellipse(cx + 400, cy + 190, 150, 190, FUR)
    sd.fur_tufts(cv, cx, cy, rx, ry, [FUR, FUR_LIGHT], 110, 52, seed=17)
    # forehead tabby stripes (the classic M)
    for (dx, ln, lean) in ((-150, 120, -16), (-52, 150, -5), (52, 150, 5),
                           (150, 120, 16)):
        cv.thick_line(cx + dx, cy - ry + 66, cx + dx + lean,
                      cy - ry + 66 + ln, STRIPE, 36)
    # cheek stripes
    for sgn in (-1, 1):
        for i, dy in enumerate((-30, 52, 134)):
            cv.thick_line(cx + sgn * (rx - 36), cy + dy,
                          cx + sgn * (rx - 190), cy + dy + 30 - i * 12,
                          STRIPE, 30)
    # cream muzzle
    cv.grad_ellipse(cx, cy + 196, 252, 168, CREAM, (246, 220, 186))
    cv.ellipse(cx - 150, cy + 150, 120, 104, CREAM)
    cv.ellipse(cx + 150, cy + 150, 120, 104, CREAM)
    # blush: caught red-pawed
    for sgn in (-1, 1):
        sd.radial_glow(cv, cx + sgn * 330, cy + 150, 110, 76,
                       sd.mix(FUR, (250, 140, 130), 0.6), lambda yy: FUR,
                       inner=0.1, outer=1.0)
    # ---- the innocent denying face ----
    # raised, pleading eyebrows
    for sgn in (-1, 1):
        ex = cx + sgn * 178
        cv.arc(ex, cy - 150, 118, 66, 205, 335, STRIPE, 26)
    # huge wide eyes looking up at the viewer, pupils big and pleading
    for sgn in (-1, 1):
        ex, ey = cx + sgn * 178, cy - 18
        cv.ellipse(ex, ey, 104, 124, WHITE, outline=FUR_DARK, ow=10)
        cv.ellipse(ex - 16, ey - 26, 62, 74, EYE_GREEN)
        cv.ellipse(ex - 16, ey - 26, 62, 74, EYE_GREEN, outline=(30, 110, 60),
                   ow=8)
        cv.ellipse(ex - 16, ey - 26, 34, 48, DARK)          # dilated pupil
        cv.ellipse(ex - 40, ey - 66, 22, 28, WHITE)         # main highlight
        cv.ellipse(ex + 8, ey + 6, 11, 14, WHITE)           # second sparkle
        # upper lid line, slightly drooped for maximum innocence
        cv.arc(ex, ey - 6, 104, 124, 180, 360, DARK, 15)
        # tiny lower-lid shine line
        cv.arc(ex, ey + 16, 88, 104, 30, 150, sd.mix(FUR, WHITE, 0.5), 9)
    # nose: small pink triangle
    cv.polygon([(cx - 44, cy + 128), (cx + 44, cy + 128), (cx, cy + 178)],
               PINK_DARK)
    cv.ellipse(cx - 14, cy + 140, 13, 8, sd.tint(PINK, 0.5))
    # tight little "w" mouth of a cat who definitely did nothing
    cv.thick_line(cx, cy + 178, cx, cy + 208, DARK, 10)
    cv.arc(cx - 42, cy + 196, 44, 34, 15, 165, DARK, 12)
    cv.arc(cx + 42, cy + 196, 44, 34, 15, 165, DARK, 12)
    # chin
    cv.ellipse(cx, cy + 292, 74, 40, sd.mix(CREAM, WHITE, 0.4))
    # whiskers, fanned wide in alarm
    for sgn in (-1, 1):
        for i, (dy, lift) in enumerate(((-6, -52), (34, -8), (74, 40))):
            x0 = cx + sgn * 196
            y0 = cy + 150 + dy
            sd.bezier(cv, (x0, y0), (x0 + sgn * 190, y0 + lift - 26),
                      (x0 + sgn * 330, y0 + lift), (x0 + sgn * 430, y0 + lift + 22),
                      (255, 252, 246), 9, steps=26)
    # sweat drop of the truly innocent
    sx, sy = cx + 452, cy - 210
    cv.polygon([(sx, sy - 74), (sx - 40, sy + 26), (sx + 40, sy + 26)],
               (140, 210, 245))
    cv.ellipse(sx, sy + 30, 42, 44, (140, 210, 245))
    cv.ellipse(sx - 14, sy + 14, 12, 18, WHITE)


def draw_halo(cv):
    # tilted halo, slipping: innocence not quite staying on
    cx, cy, rx, ry, tilt = 1296, 222, 252, 62, -13
    sd.radial_glow(cv, cx, cy, 330, 130, sd.mix(WALL_BOT, GOLD, 0.5),
                   lambda yy: sd.vgrad_color([(0.0, WALL_TOP), (1.0, WALL_BOT)],
                                             yy, 0, 1360),
                   inner=0.1, outer=1.0)
    cos_t = sd.math.cos(sd.math.radians(tilt))
    sin_t = sd.math.sin(sd.math.radians(tilt))
    for width, col in ((34, sd.shade(GOLD, 0.18)), (22, GOLD),
                       (9, (255, 240, 190))):
        pts = []
        for i in range(49):
            a = 2 * sd.math.pi * i / 48
            px, py = rx * sd.math.cos(a), ry * sd.math.sin(a)
            pts.append((int(cx + px * cos_t - py * sin_t),
                        int(cy + px * sin_t + py * cos_t)))
        for a, b in zip(pts, pts[1:]):
            cv.thick_line(a[0], a[1], b[0], b[1], col, width)
    for (x, y, s) in ((952, 196, 30), (1560, 150, 36), (1470, 300, 24)):
        sd.sparkle(cv, x, y, s, (255, 232, 160))


def draw_atmosphere(cv):
    # exclamation of being caught, popping by the raised paw
    text(cv, 716, 356, "!", 13, (255, 220, 120))
    text(cv, 720, 360, "!", 13, ALERT)
    # a few more sparkles around the face
    for (x, y, s) in ((806, 470, 26), (1856, 560, 30), (640, 1300, 22)):
        sd.sparkle(cv, x, y, s, (255, 236, 180))
    # fur stroke texture over head and body (short deterministic strokes)
    rng = sd.LCG(53)
    for (cx, cy, rx, ry) in ((1340, 705, 440, 400), (1280, 1215, 540, 295)):
        for _ in range(430):
            a = rng.uniform(0, 6.283)
            r = rng.uniform(0.25, 0.97)
            x = int(cx + rx * r * sd.math.cos(a))
            y = int(cy + ry * r * sd.math.sin(a))
            if 980 < x < 1720 and 480 < y < 1080:
                continue  # keep the face clean
            ln = rng.randint(16, 40)
            col = rng.choice([FUR_LIGHT, FUR, sd.tint(FUR, 0.35),
                              sd.mix(FUR, FUR_DARK, 0.4)])
            cv.thick_line(x, y, x + ln // 3, y + ln, col, 4)
    # whole-picture watercolour grain (dense detail, big honest bytes)
    sd.speckle(cv, 0, 0, W, H, 34000,
               [(255, 240, 214), (210, 220, 235), (240, 214, 180),
                (226, 200, 170)],
               seed=137, rmin=1, rmax=3)
    # second/third grain layers with fresh seeds (one LCG stream saturates:
    # its low bits cycle, so more dots from the same seed repeat exactly)
    sd.speckle(cv, 0, 0, W, H, 22000,
               [(248, 232, 204), (198, 214, 230), (232, 204, 168)],
               seed=99991, rmin=2, rmax=4)
    sd.speckle(cv, 0, 0, W, H, 16000,
               [(255, 246, 226), (220, 228, 240), (244, 220, 188)],
               seed=424243, rmin=1, rmax=2)
    sd.speckle(cv, 0, 0, W, H, 20000,
               [(240, 222, 196), (206, 220, 234), (236, 210, 176)],
               seed=777001, rmin=1, rmax=3)


def main():
    cv = sd.Canvas(W, H, WALL_BOT)
    draw_room(cv)
    draw_monitor(cv)
    draw_desk(cv)
    draw_keyboard(cv)
    draw_tail(cv)
    draw_body(cv)
    draw_planted_paw(cv)
    draw_raised_paw(cv)
    draw_head(cv)
    draw_halo(cv)
    draw_atmosphere(cv)
    sd.save(cv, sd.output_path("entry.png"), 1024, 1024)


if __name__ == "__main__":
    main()
