"""HoopLife round 9 - premium logo directions (A Three-Point, B Playbook, C Club Seal).
All letters are real font outlines converted to SVG paths (no live text), so the SVGs render the same everywhere.
The approved B1 icon is copied byte-for-byte from CHECKPOINT-v2-Basketball-B1 (never redrawn).
Run: <video-studio>/03_tools/.venv/Scripts/python.exe make_logos.py   (needs fontTools)
"""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "files"; OUT.mkdir(exist_ok=True)
FONTDIR = Path(__file__).resolve().parents[4] / "video-studio" / "02_templates" / "fonts"
BLACK, RED, ASH, PAPER, ASH9 = "#0B0B0C", "#D7262E", "#8E8C88", "#EDEBE7", "#2B2B2F"


# ---- B1 (unchanged geometry; only the stroke colour is swapped for the light/1-colour versions) ----
def b1(tx, ty, scale, ink="#FFFFFF", pulse=RED, sw=12):
    return (f'<g transform="translate({tx:.2f},{ty:.2f}) scale({scale:.4f})" fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="100" cy="100" r="84" stroke="{ink}"/><path d="M42,42 C64,76 64,124 42,158" stroke="{ink}"/>'
            f'<path d="M158,42 C136,76 136,124 158,158" stroke="{ink}"/><path d="M16,100 H58" stroke="{ink}"/><path d="M142,100 H184" stroke="{ink}"/>'
            f'<path d="M100,16 V60" stroke="{ink}"/><path d="M100,140 V184" stroke="{ink}"/>'
            f'<polyline points="58,100 81,100 90,72 100,128 110,100 142,100" stroke="{pulse}"/></g>')


class Font:
    def __init__(self, path):
        self.f = TTFont(str(path)); self.gs = self.f.getGlyphSet(); self.cmap = self.f.getBestCmap()
        self.cap = self.f["OS/2"].sCapHeight or self.f["head"].unitsPerEm * 0.7; self.hmtx = self.f["hmtx"]

    def glyph(self, ch, x, y, cap, rot=0.0):
        """ch drawn with its baseline-left at (x, y), cap height = cap px, rotated rot radians (clockwise) about (x, y)."""
        sc = cap / self.cap; name = self.cmap[ord(ch)]; c, s = math.cos(rot), math.sin(rot)
        pen = SVGPathPen(self.gs); self.gs[name].draw(TransformPen(pen, (sc * c, sc * s, sc * s, -sc * c, x, y)))
        return pen.getCommands(), self.hmtx[name][0] * sc

    def adv(self, ch, cap):
        return self.hmtx[self.cmap[ord(ch)]][0] * cap / self.cap

    def width(self, txt, cap, track=0.0):
        return sum(self.adv(ch, cap) for ch in txt) + track * cap * (len(txt) - 1)

    def text(self, txt, x, y, cap, track=0.0, kern=None):
        d, cx = [], x
        for i, ch in enumerate(txt):
            if ch != " ":
                d.append(self.glyph(ch, cx, y, cap)[0])
            cx += self.adv(ch, cap) + track * cap + (kern or {}).get(txt[i:i + 2], 0) * cap
        return " ".join(d), cx - x - track * cap

    def text_on_circle(self, txt, cx, cy, r, cap, mid_angle, track=0.0, outside=True):
        """Letters around a circle, centred on mid_angle (radians, 0 = up, clockwise). outside=True reads clockwise on top; False reads along the bottom."""
        widths = [self.adv(ch, cap) + track * cap for ch in txt]; total = sum(widths) - track * cap
        span = total / r; a = mid_angle - span / 2 if outside else mid_angle + span / 2; d = []
        for ch, w in zip(txt, widths):
            gw = self.adv(ch, cap); am = a + (gw / 2) / r * (1 if outside else -1)
            if ch != " ":
                if outside:      # baseline on the circle, glyph upright pointing outwards
                    px, py = cx + r * math.sin(am), cy - r * math.cos(am); rot = am
                    bx, by = px - (gw / 2) * math.cos(rot), py - (gw / 2) * math.sin(rot)
                else:            # bottom text: baseline outside the circle of radius r+cap, glyph upright reading left-to-right
                    rr = r + cap; px, py = cx + rr * math.sin(am), cy - rr * math.cos(am); rot = am + math.pi
                    bx, by = px - (gw / 2) * math.cos(rot), py - (gw / 2) * math.sin(rot)
                d.append(self.glyph(ch, bx, by, cap, rot)[0])
            a += (w / r) * (1 if outside else -1)
        return " ".join(d)


ARCHIVO = Font(FONTDIR / "archivoblack" / "ArchivoBlack-Regular.ttf")
SHOULDERS = Font(FONTDIR / "_static" / "BigShouldersDisplay-Black.ttf")
MONO = Font(FONTDIR / "_static" / "JetBrainsMono-Bold.ttf")
MONO_M = Font(FONTDIR / "_static" / "JetBrainsMono-Medium.ttf")


def svg(w, h, body, bg=None):
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{r}{body}</svg>'


def save(name, s):
    (OUT / name).write_text(s, encoding="utf-8")


THEMES = {"dark": dict(bg=BLACK, ink=PAPER, ink_b1="#FFFFFF", sub=ASH, red=RED),
          "light": dict(bg=PAPER, ink=BLACK, ink_b1=BLACK, sub="#6B6A67", red=RED),
          "red": dict(bg=RED, ink=PAPER, ink_b1=PAPER, sub=PAPER, red=BLACK),
          "transparent-white": dict(bg=None, ink="#FFFFFF", ink_b1="#FFFFFF", sub="#FFFFFF", red="#FFFFFF"),
          "transparent-black": dict(bg=None, ink=BLACK, ink_b1=BLACK, sub=BLACK, red=BLACK)}


# ================= A  HALF-COURT  (B1 = the ball at the basket, a three-point arc around it, the wordmark = the baseline) =================
TRACK_A = 0.03


def halfcourt(x0, yb, cap, t, line_w=None):
    """Wordmark on the baseline + three-point line (two short corner legs + circular arc) concentric with B1. Returns svg body, (top, bottom) extents."""
    w = ARCHIVO.width("HOOPLIFE", cap, TRACK_A); d, _ = ARCHIVO.text("HOOPLIFE", x0, yb, cap, TRACK_A)
    cx = x0 + w / 2
    r = w * 0.37; ball_r = r * 0.42; sc = ball_r / 90; lw = line_w or 12 * sc * 0.6   # court line = 60 % of the B1 stroke
    gap = cap * 0.30; y_t = yb - cap - gap               # the line stops a little above the letters (breathing room)
    by = y_t - ball_r - cap * 0.10                       # ball centre: clear of the word
    cy = by + ball_r * 0.35; leg = y_t - cy              # arc centre a little below the ball = the basket sits inside the arc
    arc = (f'<path d="M{cx - r:.2f},{y_t:.2f} V{cy:.2f} A{r:.2f},{r:.2f} 0 0 1 {cx + r:.2f},{cy:.2f} V{y_t:.2f}" fill="none" '
           f'stroke="{t["ink"]}" stroke-width="{lw:.2f}" stroke-linecap="butt"/>')
    icon = b1(cx - 100 * sc, by - 100 * sc, sc, t["ink_b1"], t["red"])
    return f'<path d="{d}" fill="{t["ink"]}"/>' + arc + icon, (cy - r, yb), w


def direction_a():
    for tn, t in THEMES.items():
        uid = tn.replace("-", "")
        W, H = 1200, 1200; cap = 104
        w = ARCHIVO.width("HOOPLIFE", cap, TRACK_A)
        body, (top, bot), _ = halfcourt((W - w) / 2, 0, cap, t)
        tx = "ONE COURT.  ONE FAMILY."; trk = 0.42; tw = MONO_M.width(tx, 22, trk)
        total = (bot - top) + 70 + 22; y0 = (H - total) / 2 - top          # centre the whole lock-up vertically
        tag, _ = MONO_M.text(tx, (W - tw) / 2, 70 + 22, 22, trk)
        save(f"A-halfcourt-stacked-{tn}.svg", svg(W, H, f'<g transform="translate(0,{y0:.2f})">{body}<path d="{tag}" fill="{t["sub"]}"/></g>', t["bg"]))
        # wordmark only (custom-kerned, flush)
        W2, H2 = 1600, 460; cap2 = 170; w2 = ARCHIVO.width("HOOPLIFE", cap2, TRACK_A)
        d2, _ = ARCHIVO.text("HOOPLIFE", (W2 - w2) / 2, 315, cap2, TRACK_A)
        save(f"A-halfcourt-wordmark-{tn}.svg", svg(W2, H2, f'<path d="{d2}" fill="{t["ink"]}"/>', t["bg"]))
        # horizontal lock-up: B1 + wordmark + mono line
        cap3 = 120; w3 = ARCHIVO.width("HOOPLIFE", cap3, TRACK_A); ix = 100; isz = 1.15; gapx = 60
        icon = b1(ix - 10 * isz, 230 - 100 * isz, isz, t["ink_b1"], t["red"])
        wx = ix + 180 * isz + gapx; d3, _ = ARCHIVO.text("HOOPLIFE", wx, 230 + cap3 / 2 - 14, cap3, TRACK_A)
        tx = "ONE COURT. ONE FAMILY."; base = MONO_M.width(tx, 19, 0); trk = (w3 - base) / (19 * (len(tx) - 1))
        tg3, tw3 = MONO_M.text(tx, wx, 230 + cap3 / 2 + 44, 19, trk)
        Wd = int(wx + w3 + 100)
        save(f"A-halfcourt-horizontal-{tn}.svg", svg(Wd, 460, icon + f'<path d="{d3}" fill="{t["ink"]}"/><path d="{tg3}" fill="{t["sub"]}"/>', t["bg"]))


# ================= B  PLAYBOOK  (tall condensed wordmark + one clean play) =================
def direction_b():
    for tn, t in THEMES.items():
        W, H = 1600, 740; cap = 300; track = 0.06
        w = SHOULDERS.width("HOOPLIFE", cap, track); x0 = (W - w) / 2; yb = 560
        d, _ = SHOULDERS.text("HOOPLIFE", x0, yb, cap, track)
        # letter positions for the route
        xs, cx = [], x0
        for ch in "HOOPLIFE":
            xs.append((cx, SHOULDERS.adv(ch, cap))); cx += SHOULDERS.adv(ch, cap) + track * cap
        o1 = xs[1][0] + xs[1][1] / 2; e_x = xs[7][0] + xs[7][1] * 0.55
        top = yb - cap
        # route: from above the first O, a dashed arc over the word to a red arrow landing on the E
        sx, sy = o1, top - 40; ex, ey = e_x, top - 30
        c1x, c1y = sx + (ex - sx) * 0.25, top - 230; c2x, c2y = sx + (ex - sx) * 0.75, top - 230
        route = (f'<path d="M{sx + 20:.1f},{sy - 64:.1f} C{c1x:.1f},{c1y:.1f} {c2x:.1f},{c2y:.1f} {ex:.1f},{ey - 18:.1f}" fill="none" stroke="{t["sub"]}" '
                 f'stroke-width="7" stroke-linecap="round" stroke-dasharray="2 22"/>')
        ah = f'<path d="M{ex - 20:.1f},{ey - 46:.1f} L{ex:.1f},{ey - 8:.1f} L{ex + 20:.1f},{ey - 46:.1f} Z" fill="{t["red"]}"/>'
        # the X (defender) over P/L and the player number on the first O
        xx = xs[4][0] - track * cap * 0.5; xy = top - 150; k = 20
        xmark = f'<path d="M{xx - k},{xy - k} L{xx + k},{xy + k} M{xx + k},{xy - k} L{xx - k},{xy + k}" stroke="{t["sub"]}" stroke-width="8" stroke-linecap="round"/>'
        n1, _ = MONO.text("1", sx - 9, sy - 30, 26)
        pc = f'<circle cx="{sx:.1f}" cy="{sy - 42:.1f}" r="27" fill="none" stroke="{t["red"]}" stroke-width="5"/>'
        lab, lw = MONO_M.text("PLAY 01", 0, 0, 24, 0.3); lab, _ = MONO_M.text("PLAY 01", x0, yb + 80, 24, 0.3)
        tag, tw = MONO_M.text("ONE COURT. ONE FAMILY.", 0, 0, 24, 0.3); tag, _ = MONO_M.text("ONE COURT. ONE FAMILY.", x0 + w - tw, yb + 80, 24, 0.3)
        rule = f'<path d="M{x0 + lw + 40:.1f},{yb + 70:.1f} H{x0 + w - tw - 40:.1f}" stroke="{t["sub"]}" stroke-width="2"/>'
        body = (f'<path d="{d}" fill="{t["ink"]}"/>' + route + ah + xmark + pc + f'<path d="{n1}" fill="{t["red"]}"/>'
                + f'<path d="{lab}" fill="{t["sub"]}"/><path d="{tag}" fill="{t["sub"]}"/>' + rule)
        save(f"B-playbook-wordmark-{tn}.svg", svg(W, H, body, t["bg"]))


# ================= C  CLUB SEAL  (circular emblem for merch, avatar alt, patches) =================
def direction_c():
    for tn, t in THEMES.items():
        S = 1200; c = S / 2; R1, R2 = 560, 536           # outer ring, inner ring
        body = (f'<circle cx="{c}" cy="{c}" r="{R1}" fill="none" stroke="{t["ink"]}" stroke-width="10"/>'
                f'<circle cx="{c}" cy="{c}" r="{R2}" fill="none" stroke="{t["ink"]}" stroke-width="3"/>'
                f'<circle cx="{c}" cy="{c}" r="392" fill="none" stroke="{t["ink"]}" stroke-width="3"/>')
        top = ARCHIVO.text_on_circle("HOOPLIFE COMMUNITY", c, c, 438, 54, 0.0, 0.16, outside=True)
        bot = MONO.text_on_circle("ONE COURT · ONE FAMILY", c, c, 420, 36, math.pi, 0.30, outside=False)
        body += f'<path d="{top}" fill="{t["ink"]}"/><path d="{bot}" fill="{t["sub"]}"/>'
        for side in (-1, 1):                               # red diamonds between the two texts
            a = side * math.radians(98); px, py = c + 462 * math.sin(a), c - 462 * math.cos(a); k = 13
            body += f'<path d="M{px},{py - k} L{px + k},{py} L{px},{py + k} L{px - k},{py} Z" fill="{t["red"]}"/>'
        body += b1(c - 180, c - 180, 1.80, t["ink_b1"], t["red"])
        l, lw = MONO.text("CHN", 0, 0, 30, 0.25); l, _ = MONO.text("CHN", c - 280 - lw / 2, c + 12, 30, 0.25)
        r_, rw = MONO.text("2026", 0, 0, 30, 0.25); r_, _ = MONO.text("2026", c + 280 - rw / 2, c + 12, 30, 0.25)
        body += f'<path d="{l}" fill="{t["sub"]}"/><path d="{r_}" fill="{t["sub"]}"/>'
        save(f"C-clubseal-{tn}.svg", svg(S, S, body, t["bg"]))


if __name__ == "__main__":
    direction_a(); direction_b(); direction_c()
    print("written:", len(list(OUT.glob("*.svg"))), "svg files in", OUT)
