#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard (v2).

A huge orange tabby caught red-pawed: airplane ears, guilty side-eye
glancing away from the crime, one paw raised in a "not me" stop gesture,
the other stretched into the foreground still pressing a glowing ENTER
key, while the monitor behind glows with gibberish and an EMAIL SENT!
popup. Pure stdlib, deterministic, 1024x1024 PNG.
"""
import math
import os
import random
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stdlib_draw import Canvas

OUT = (74, 38, 18)          # cartoon outline brown
ORANGE = (246, 152, 62)
ORANGE_D = (222, 116, 40)
ORANGE_L = (252, 182, 96)
CREAM = (255, 240, 214)
PINK = (244, 130, 150)
PINK_D = (224, 92, 120)
NAVY = (28, 36, 54)
KEY = (238, 241, 246)
KEY_SH = (176, 186, 202)
RED = (228, 48, 48)
GOLD = (252, 204, 72)
TEAL_TXT = (24, 84, 96)


def sparkle(c, cx, cy, r, color=GOLD):
    c.poly([(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy),
            (cx + r * 0.22, cy + r * 0.22), (cx, cy + r),
            (cx - r * 0.22, cy + r * 0.22), (cx - r, cy),
            (cx - r * 0.22, cy - r * 0.22)], color)


def sweat(c, cx, cy, r):
    c.poly([(cx, cy - r * 1.7), (cx + r * 0.85, cy + r * 0.3),
            (cx - r * 0.85, cy + r * 0.3)], (110, 200, 245))
    c.circle(cx, cy + r * 0.35, r * 0.85, (110, 200, 245))
    c.circle(cx - r * 0.3, cy + r * 0.15, r * 0.28, (225, 248, 255))


def paw_print(c, cx, cy, s, color):
    c.ellipse(cx, cy, 16 * s, 13 * s, color)
    for dx, dy in ((-20, -14), (-7, -20), (7, -20), (20, -14)):
        c.ellipse(cx + dx * s, cy + dy * s, 6.5 * s, 8.5 * s, color)


def monitor(c):
    c.rrect(30, 58, 532, 482, 20, (16, 22, 34))
    c.rrect(52, 80, 488, 438, 12, (206, 236, 238))
    for i, col in enumerate((RED, GOLD, (84, 200, 120))):
        c.circle(84 + i * 38, 108, 13, col)
    c.text(196, 94, "MAIL", 4, TEAL_TXT)
    lines = [
        ("ASDFGHJKL;QWERTY", TEAL_TXT),
        ("ZXCVBNM,,,,////", TEAL_TXT),
        ("QWERTY ASDF ZXCV", TEAL_TXT),
        ("JJJJJJJJJJJJJJJJ", RED),
        ("ASDF ASDF ASDF", TEAL_TXT),
    ]
    for i, (txt, col) in enumerate(lines):
        c.text(78, 140 + i * 44, txt, 4, col)
    c.rect(78 + 15 * 24, 140 + 4 * 44, 16, 28, RED)  # cursor block
    # the popup that gives the game away
    c.rrect(72, 368, 448, 132, 16, RED)
    c.rrect(79, 375, 434, 118, 12, (255, 252, 244))
    c.rrect(92, 396, 62, 44, 6, GOLD)                # envelope
    c.poly([(92, 396), (154, 396), (123, 428)], (232, 168, 44))
    # sized to stay clear of the cat's head overlapping the popup's right
    c.text(166, 390, "EMAIL SENT!", 3.8, RED)
    c.text(168, 442, "TO: EVERYONE", 3, TEAL_TXT)
    # sticky note
    c.rect(492, 150, 66, 66, (255, 222, 92))
    for i in range(3):
        c.rect(502, 166 + i * 16, 46, 6, (150, 120, 40))
    # stand
    c.poly([(240, 540), (352, 540), (386, 700), (206, 700)], (16, 22, 34))


def keyboard(c):
    # perspective body: narrow top edge, wide bottom edge
    top_y, bot_y = 692, 1012
    top_l, top_r, bot_l, bot_r = 168, 936, 36, 998
    c.poly([(top_l, top_y), (top_r, top_y), (bot_r, bot_y), (bot_l, bot_y)],
           (18, 24, 40))
    c.poly([(top_l + 14, top_y + 12), (top_r - 14, top_y + 12),
            (bot_r - 16, bot_y - 14), (bot_l + 16, bot_y - 14)], NAVY)

    def edge(t):
        return (top_l + (bot_l - top_l) * t, top_r + (bot_r - top_r) * t,
                top_y + (bot_y - top_y) * t)

    rows = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    for ri, letters in enumerate(rows):
        t0, t1 = 0.04 + ri * 0.24, 0.04 + (ri + 1) * 0.24 - 0.035
        l0, r0, y0 = edge(t0)
        l1, r1, y1 = edge(t1)
        n = len(letters)
        for ki, ch in enumerate(letters):
            f0, f1 = ki / n, (ki + 1) / n
            gap = 5
            quad = [(l0 + (r0 - l0) * f0 + gap, y0 + 4),
                    (l0 + (r0 - l0) * f1 - gap, y0 + 4),
                    (l1 + (r1 - l1) * f1 - gap, y1 - 4),
                    (l1 + (r1 - l1) * f0 + gap, y1 - 4)]
            c.poly([(x, y + 7) for x, y in quad], KEY_SH)
            c.poly(quad, KEY)
            cx = sum(p[0] for p in quad) / 4
            cy = sum(p[1] for p in quad) / 4
            c.text_centered(cx, cy - 8, ch, 2.4, (70, 84, 110))
    # bottom row: two keys + long spacebar
    l0, r0, y0 = edge(0.79)
    l1, r1, y1 = edge(0.965)
    for f0, f1 in ((0.0, 0.16), (0.18, 0.78), (0.80, 1.0)):
        quad = [(l0 + (r0 - l0) * f0 + 5, y0 + 4),
                (l0 + (r0 - l0) * f1 - 5, y0 + 4),
                (l1 + (r1 - l1) * f1 - 5, y1 - 4),
                (l1 + (r1 - l1) * f0 + 5, y1 - 4)]
        c.poly([(x, y + 7) for x, y in quad], KEY_SH)
        c.poly(quad, KEY)
    # paw-print trail across the keys: the evidence
    paw_print(c, 268, 752, 0.85, (214, 150, 130))
    paw_print(c, 720, 806, 0.95, (214, 150, 130))
    paw_print(c, 852, 918, 1.05, (200, 140, 122))
    # the pressed ENTER key, glowing under the paw
    c.ellipse(505, 902, 168, 96, (255, 140, 60))
    c.ellipse(505, 902, 142, 80, (255, 96, 52))
    quad = [(392, 828), (618, 828), (640, 972), (370, 972)]
    c.poly([(x, y + 10) for x, y in quad], (150, 30, 30))
    c.poly(quad, RED)
    c.poly([(404, 840), (606, 840), (622, 958), (388, 958)], (240, 72, 60))
    c.text_centered(505, 938, "ENTER", 4, (255, 255, 255))


def cat(c):
    # tail curling up the right side
    c.arc(884, 742, 96, 168, -1.25, 1.9, 76, OUT)
    c.arc(884, 742, 96, 168, -1.25, 1.9, 62, ORANGE)
    for a in (-0.7, -0.1, 0.55, 1.2):
        x = 884 + 96 * math.cos(a)
        y = 742 + 168 * math.sin(a)
        c.line(x - 24, y - 8, x + 24, y + 8, 13, ORANGE_D)
    c.circle(884 + 96 * math.cos(-1.25), 742 + 168 * math.sin(-1.25), 30, CREAM)
    # body + belly
    c.ellipse(724, 648, 306, 268, OUT)
    c.ellipse(724, 648, 296, 258, ORANGE)
    c.ellipse(692, 712, 176, 188, CREAM)
    for x, y, ang in ((470, 560, 0.5), (452, 660, 0.2), (972, 600, -0.5),
                      (958, 706, -0.2)):
        c.line(x - 34 * math.cos(ang), y - 34 * math.sin(ang),
               x + 34 * math.cos(ang), y + 34 * math.sin(ang), 16, ORANGE_D)
    # airplane ears: flattened sideways, the universal "caught" signal
    c.poly([(512, 232), (336, 318), (462, 404)], OUT)
    c.poly([(508, 248), (362, 316), (466, 388)], ORANGE)
    c.poly([(488, 272), (398, 314), (464, 364)], PINK)
    c.poly([(866, 232), (1024, 330), (916, 404)], OUT)
    c.poly([(870, 248), (1004, 324), (912, 388)], ORANGE)
    c.poly([(890, 272), (972, 318), (914, 364)], PINK)
    # head
    c.ellipse(690, 388, 268, 240, OUT)
    c.ellipse(690, 388, 258, 230, ORANGE)
    # forehead + cheek stripes
    for x in (612, 690, 768):
        c.line(x, 176, x + (x - 690) * 0.18, 252, 20, ORANGE_D)
    for sx, sy, ex, ey in ((448, 392, 522, 404), (452, 448, 524, 446),
                           (932, 392, 858, 404), (928, 448, 856, 446)):
        c.line(sx, sy, ex, ey, 15, ORANGE_D)
    # subtle fur strokes (seeded, deterministic)
    rng = random.Random(20261219)
    for _ in range(150):
        a = rng.uniform(0, 2 * math.pi)
        rr = math.sqrt(rng.uniform(0.25, 0.95))
        x = 690 + 258 * rr * math.cos(a)
        y = 388 + 230 * rr * math.sin(a)
        if y > 430 and abs(x - 690) < 150:
            continue  # keep the muzzle clean
        c.line(x, y, x + rng.uniform(-4, 4), y + 13, 3.5, (238, 136, 54))
    # blush
    c.ellipse(512, 478, 52, 30, (248, 164, 122))
    c.ellipse(868, 478, 52, 30, (248, 164, 122))
    # huge eyes, irises glancing LEFT toward the popup, away from the paw
    for cx in (596, 784):
        c.ellipse(cx, 382, 62, 76, OUT)
        c.ellipse(cx, 382, 55, 69, (255, 255, 255))
        c.circle(cx - 24, 358, 36, (38, 168, 96))
        c.circle(cx - 24, 358, 19, (18, 24, 20))
        c.circle(cx - 36, 344, 11, (255, 255, 255))
        c.circle(cx - 12, 374, 6, (255, 255, 255))
        # raised innocent brows
        c.arc(cx, 316, 56, 40, math.pi * 1.12, math.pi * 1.88, 11, OUT)
    # muzzle, nose, flat denial mouth
    c.ellipse(690, 500, 138, 86, CREAM)
    c.poly([(664, 470), (716, 470), (690, 498)], PINK_D)
    c.line(690, 498, 690, 516, 7, OUT)
    pts = [(636, 524), (662, 514), (690, 524), (718, 514), (744, 524)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        c.line(x0, y0, x1, y1, 8, OUT)
    c.ellipse(690, 556, 34, 17, (255, 248, 232))
    # whiskers
    for sx, sy, ex, ey in ((566, 486, 392, 452), (562, 512, 398, 516),
                           (570, 538, 420, 578), (814, 486, 988, 452),
                           (818, 512, 982, 516), (810, 538, 960, 578)):
        c.line(sx, sy, ex, ey, 5, (255, 255, 255))
    sweat(c, 428, 262, 26)
    sweat(c, 952, 252, 22)
    # shock lines by the head
    for x0, y0, x1, y1 in ((404, 368, 356, 348), (410, 428, 360, 428),
                           (976, 368, 1018, 346)):
        c.line(x0, y0, x1, y1, 9, GOLD)


def paws(c):
    # raised "stop / not me" paw, pads to camera
    c.line(548, 648, 452, 556, 112, OUT)
    c.line(548, 648, 452, 556, 98, ORANGE)
    c.circle(442, 540, 80, OUT)
    c.circle(442, 540, 72, ORANGE)
    c.ellipse(442, 562, 38, 32, PINK)
    for dx, dy in ((-46, -34), (-16, -50), (16, -50), (46, -34)):
        c.ellipse(442 + dx, 540 + dy, 15, 19, PINK)
    for dx in (-30, 0, 30):
        c.line(442 + dx, 486, 442 + dx, 504, 6, ORANGE_D)
    # stretched paw still pressing ENTER in the foreground; shoulder
    # starts deep in the belly so the leg grows out of the body, and the
    # paw sits high enough that the ENTER label stays readable below it
    c.line(636, 736, 522, 840, 124, OUT)
    c.line(636, 736, 522, 840, 110, ORANGE)
    for t in (0.38, 0.62):
        x = 636 + (522 - 636) * t
        y = 736 + (840 - 736) * t
        c.line(x - 34, y - 26, x + 34, y + 26, 15, ORANGE_D)
    c.ellipse(505, 868, 112, 74, OUT)
    c.ellipse(505, 868, 103, 65, ORANGE)
    for dx in (-52, -18, 18, 52):
        c.line(505 + dx, 814, 505 + dx, 848, 8, ORANGE_D)
    for dx in (-58, -20, 20, 58):
        c.ellipse(505 + dx, 920, 15, 11, PINK)


def main():
    c = Canvas(1024, ss=2)
    c.vgradient((18, 34, 58), (10, 62, 68))
    # soft glow behind the cat for thumbnail contrast
    c.ellipse(700, 430, 420, 400, (24, 74, 84))
    c.ellipse(700, 430, 330, 315, (30, 92, 100))
    # desk
    c.rect(0, 786, 1024, 238, (104, 64, 38))
    c.rect(0, 786, 1024, 14, (132, 84, 50))
    monitor(c)
    cat(c)
    keyboard(c)
    paws(c)
    # popped-off keycap flying from the scene of the crime
    c.poly([(252, 612), (326, 592), (344, 664), (270, 686)], OUT)
    c.poly([(260, 614), (322, 597), (337, 660), (275, 678)], KEY)
    c.text_centered(299, 622, "Q", 4, RED)
    c.arc(298, 640, 74, 62, math.pi * 0.9, math.pi * 1.45, 6, GOLD)
    c.arc(298, 640, 96, 82, math.pi * 0.95, math.pi * 1.4, 6, GOLD)
    # slipped halo
    c.ring(742, 96, 138, 38, 26, OUT, tilt=-0.16)
    c.ring(742, 96, 138, 38, 17, GOLD, tilt=-0.16)
    sparkle(c, 596, 66, 26)
    sparkle(c, 896, 128, 20)
    sparkle(c, 150, 640, 18)
    # denial speech bubble
    c.poly([(520, 108), (596, 168), (452, 116)], (255, 255, 255))
    c.rrect(330, 16, 252, 100, 34, OUT)
    c.rrect(337, 23, 238, 86, 28, (255, 255, 255))
    c.text_centered(456, 42, "MEOW?", 7, NAVY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = c.save_png(path)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({size} bytes)")


if __name__ == "__main__":
    main()
