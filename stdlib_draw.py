"""Tiny deterministic drawing toolkit: pure stdlib, supersampled canvas,
span-based shape fills, 5x7 bitmap text, PNG writer."""
import math
import struct
import zlib

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11100", "10010", "10001", "10001", "10001", "10010", "11100"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "01010", "00100", "00100", "00100", "01010", "10001"],
    "Y": ["10001", "01010", "00100", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    ";": ["00000", "00100", "00100", "00000", "00100", "00100", "01000"],
    ":": ["00000", "00100", "00100", "00000", "00100", "00100", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "00000", "00100"],
    ",": ["00000", "00000", "00000", "00000", "00100", "00100", "01000"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "@": ["01110", "10001", "10111", "10101", "10110", "10000", "01110"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    " ": ["00000"] * 7,
}


class Canvas:
    def __init__(self, size=1024, ss=2):
        self.size = size
        self.ss = ss
        self.w = size * ss
        self.px = bytearray(self.w * self.w * 3)

    def _span(self, y, x0, x1, color):
        if y < 0 or y >= self.w:
            return
        x0 = max(0, int(x0))
        x1 = min(self.w - 1, int(x1))
        if x1 < x0:
            return
        i = (y * self.w + x0) * 3
        self.px[i:i + (x1 - x0 + 1) * 3] = bytes(color) * (x1 - x0 + 1)

    def fill(self, color):
        self.px[:] = bytes(color) * (self.w * self.w)

    def vgradient(self, top, bottom):
        for y in range(self.w):
            t = y / (self.w - 1)
            c = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
            self._span(y, 0, self.w - 1, c)

    def rect(self, x, y, w, h, color):
        s = self.ss
        for yy in range(int(y * s), int((y + h) * s)):
            self._span(yy, x * s, (x + w) * s - 1, color)

    def rrect(self, x, y, w, h, r, color):
        s = self.ss
        for yy in range(int(y * s), int((y + h) * s)):
            cy = yy / s
            dy = max(y + r - cy, cy - (y + h - r), 0)
            inset = r - math.sqrt(max(0.0, r * r - dy * dy)) if dy else 0
            self._span(yy, (x + inset) * s, (x + w - inset) * s - 1, color)

    def ellipse(self, cx, cy, rx, ry, color):
        s = self.ss
        for yy in range(int((cy - ry) * s), int((cy + ry) * s) + 1):
            t = (yy / s - cy) / ry
            if abs(t) > 1:
                continue
            dx = rx * math.sqrt(1 - t * t)
            self._span(yy, (cx - dx) * s, (cx + dx) * s, color)

    def circle(self, cx, cy, r, color):
        self.ellipse(cx, cy, r, r, color)

    def poly(self, pts, color):
        s = self.ss
        ys = [p[1] for p in pts]
        for yy in range(int(min(ys) * s), int(max(ys) * s) + 1):
            cy = yy / s
            xs = []
            for i in range(len(pts)):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % len(pts)]
                if (y0 <= cy < y1) or (y1 <= cy < y0):
                    xs.append(x0 + (cy - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self._span(yy, xs[i] * s, xs[i + 1] * s, color)

    def line(self, x0, y0, x1, y1, width, color):
        dist = math.hypot(x1 - x0, y1 - y0)
        steps = max(1, int(dist / max(1.0, width * 0.35)))
        for i in range(steps + 1):
            t = i / steps
            self.circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, width / 2, color)

    def arc(self, cx, cy, rx, ry, a0, a1, width, color):
        steps = max(8, int(abs(a1 - a0) * max(rx, ry) / max(1.0, width * 0.35)))
        for i in range(steps + 1):
            a = a0 + (a1 - a0) * i / steps
            self.circle(cx + rx * math.cos(a), cy + ry * math.sin(a),
                        width / 2, color)

    def ring(self, cx, cy, rx, ry, width, color, tilt=0.0):
        steps = 220
        ca, sa = math.cos(tilt), math.sin(tilt)
        for i in range(steps + 1):
            a = 2 * math.pi * i / steps
            ex, ey = rx * math.cos(a), ry * math.sin(a)
            self.circle(cx + ex * ca - ey * sa, cy + ex * sa + ey * ca,
                        width / 2, color)

    def text(self, x, y, s, scale, color, tracking=1):
        """Bitmap text; scale = output px per font pixel. Returns width."""
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT[" "])
            for row_i, row in enumerate(glyph):
                for col_i, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cx + col_i * scale, y + row_i * scale,
                                  scale, scale, color)
            cx += (5 + tracking) * scale
        return cx - x - tracking * scale

    def text_width(self, s, scale, tracking=1):
        return len(s) * (5 + tracking) * scale - tracking * scale

    def text_centered(self, cx, y, s, scale, color, tracking=1):
        self.text(cx - self.text_width(s, scale, tracking) / 2, y, s,
                  scale, color, tracking)

    def save_png(self, path):
        """Box-downsample by ss, write RGB PNG."""
        w, s, out = self.w, self.ss, self.size
        raw = bytearray()
        src = self.px
        for oy in range(out):
            raw.append(0)
            for ox in range(out):
                r = g = b = 0
                for dy in range(s):
                    base = ((oy * s + dy) * w + ox * s) * 3
                    for dx in range(s):
                        i = base + dx * 3
                        r += src[i]
                        g += src[i + 1]
                        b += src[i + 2]
                n = s * s
                raw += bytes((r // n, g // n, b // n))
        def chunk(kind, data):
            c = struct.pack(">I", len(data)) + kind + data
            return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        png = (b"\x89PNG\r\n\x1a\n"
               + chunk(b"IHDR", struct.pack(">IIBBBBB", out, out, 8, 2, 0, 0, 0))
               + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
               + chunk(b"IEND", b""))
        with open(path, "wb") as f:
            f.write(png)
        return len(png)
