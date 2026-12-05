"""HoopLife round 10 - FRESH logo directions (nothing reused from earlier rounds).
  A  KOLAM BALL   - a basketball drawn the way Chennai draws a kolam: dots first, then one continuous line looping around them.
  B  COURT H      - a top-down basketball court that is also the letter H (sidelines = stems, half-court line = crossbar, centre circle).
  C  FAMILY LINK  - HOOPLIFE wordmark whose double O is two interlocked rings (over-under weave): one court, one family.
Letters are real font outlines converted to paths (no live text). Run with the video-studio venv python (needs fontTools).
"""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "files"; OUT.mkdir(exist_ok=True)
FONTDIR = Path(__file__).resolve().parents[4] / "video-studio" / "02_templates" / "fonts"
BLACK, RED, ASH, PAPER = "#0B0B0C", "#D7262E", "#8E8C88", "#EDEBE7"
THEMES = {"dark": dict(bg=BLACK, ink=PAPER, sub=ASH, red=RED, dot=PAPER),
          "light": dict(bg=PAPER, ink=BLACK, sub="#6B6A67", red=RED, dot=BLACK),
          "red": dict(bg=RED, ink=PAPER, sub=PAPER, red=BLACK, dot=PAPER),
          "mono-white": dict(bg=None, ink="#FFFFFF", sub="#FFFFFF", red="#FFFFFF", dot="#FFFFFF"),
          "mono-black": dict(bg=None, ink=BLACK, sub=BLACK, red=BLACK, dot=BLACK)}


class Font:
    def __init__(self, path):
        self.f = TTFont(str(path)); self.gs = self.f.getGlyphSet(); self.cmap = self.f.getBestCmap()
        self.cap = self.f["OS/2"].sCapHeight; self.hmtx = self.f["hmtx"]

    def adv(self, ch, cap):
        return self.hmtx[self.cmap[ord(ch)]][0] * cap / self.cap

    def width(self, txt, cap, track=0.0):
        return sum(self.adv(c, cap) for c in txt) + track * cap * (len(txt) - 1)

    def glyph(self, ch, x, y, cap):
        sc = cap / self.cap; pen = SVGPathPen(self.gs)
        self.gs[self.cmap[ord(ch)]].draw(TransformPen(pen, (sc, 0, 0, -sc, x, y))); return pen.getCommands()

    def text(self, txt, x, y, cap, track=0.0, skip=()):
        d, cx, pos = [], x, []
        for i, ch in enumerate(txt):
            pos.append((cx, self.adv(ch, cap)))
            if ch != " " and i not in skip:
                d.append(self.glyph(ch, cx, y, cap))
            cx += self.adv(ch, cap) + track * cap
        return " ".join(d), pos


ARCHIVO = Font(FONTDIR / "archivoblack" / "ArchivoBlack-Regular.ttf")
MONO = Font(FONTDIR / "_static" / "JetBrainsMono-Medium.ttf")


def svg(w, h, body, bg):
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{r}{body}</svg>'


def save(name, s):
    (OUT / name).write_text(s, encoding="utf-8")


def tagline(cx, y, size, t, txt="ONE COURT.  ONE FAMILY.", track=0.42):
    w = MONO.width(txt, size, track); d, _ = MONO.text(txt, cx - w / 2, y, size, track)
    return f'<path d="{d}" fill="{t["sub"]}"/>'


# ================= A  KOLAM BALL =================
def kolam_ball(cx, cy, R, t, sw=None, small=False, prog=1.0, dots_on=1.0):
    """Basketball as a kolam. Unit design on R = 100: rim circle, two side seams, and the cross seams that run out past the rim
    into four petal loops (the kolam 'eye') each holding a dot. Eight pulli dots sit in the eight ball panels.
    small=True: favicon cut (heavier line, no panel dots). prog (0-1) = how much of the line is drawn; dots_on (0-1) = dots placed so far
    (a kolam is drawn dots first, then the line) - used by the sting animation."""
    s = R / 100.0; sw = sw or (12.0 if small else 8.0) * s
    P = lambda x, y: f"{cx + x * s:.2f},{cy + y * s:.2f}"
    dash = "" if prog >= 1 else f' pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="{1 - max(prog, 0):.4f}"'
    st = f'fill="none" stroke="{t["ink"]}" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round"{dash}'
    paths = [f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{R:.2f}" transform="rotate(-90 {cx:.2f} {cy:.2f})" {st}/>']
    paths.append(f'<path d="M{P(-70.7, -70.7)} C{P(-38, -36)} {P(-38, 36)} {P(-70.7, 70.7)}" {st}/>')
    paths.append(f'<path d="M{P(70.7, -70.7)} C{P(38, -36)} {P(38, 36)} {P(70.7, 70.7)}" {st}/>')
    def axis(rot):
        c, sn = math.cos(rot), math.sin(rot)
        Q = lambda x, y: P(x * c - y * sn, x * sn + y * c)
        d = (f"M{Q(0, -100)} C{Q(0, -110)} {Q(-24, -118)} {Q(-24, -138)} C{Q(-24, -156)} {Q(-12, -164)} {Q(0, -164)} "
             f"C{Q(12, -164)} {Q(24, -156)} {Q(24, -138)} C{Q(24, -118)} {Q(0, -110)} {Q(0, -100)} "
             f"L{Q(0, 100)} C{Q(0, 110)} {Q(24, 118)} {Q(24, 138)} C{Q(24, 156)} {Q(12, 164)} {Q(0, 164)} "
             f"C{Q(-12, 164)} {Q(-24, 156)} {Q(-24, 138)} C{Q(-24, 118)} {Q(0, 110)} {Q(0, 100)}")
        return f'<path d="{d}" {st}/>'
    paths.append(axis(0.0)); paths.append(axis(math.pi / 2))
    dr = (7.5 if small else 5.2) * s
    pts = [] if small else [(sx * 20, sy * 30) for sx in (-1, 1) for sy in (-1, 1)] + [(sx * 72, sy * 22) for sx in (-1, 1) for sy in (-1, 1)]
    pts = [(0, -139, True)] + [(x, y, False) for (x, y) in ((139, 0), (0, 139), (-139, 0))] + [(x, y, False) for (x, y) in pts]
    n_on = int(round(dots_on * len(pts)))
    for i, (x, y, red) in enumerate(pts[:n_on]):          # the top petal dot is red: the 'one' who shows up
        paths.append(f'<circle cx="{cx + x * s:.2f}" cy="{cy + y * s:.2f}" r="{dr:.2f}" fill="{t["red"] if red else t["dot"]}"/>')
    return "".join(paths)


def direction_a():
    for tn, t in THEMES.items():
        W = H = 1200
        save(f"A-kolamball-mark-{tn}.svg", svg(W, H, kolam_ball(W / 2, H / 2, 290, t), t["bg"]))
        save(f"A-kolamball-small-{tn}.svg", svg(W, H, kolam_ball(W / 2, H / 2, 300, t, small=True), t["bg"]))
        cap = 92; track = 0.30; w = ARCHIVO.width("HOOPLIFE", cap, track); d, _ = ARCHIVO.text("HOOPLIFE", (W - w) / 2, 905, cap, track)
        body = kolam_ball(W / 2, 440, 190, t) + f'<path d="{d}" fill="{t["ink"]}"/>' + tagline(W / 2, 980, 22, t)
        save(f"A-kolamball-stacked-{tn}.svg", svg(W, H, body, t["bg"]))
        cap = 120; w = ARCHIVO.width("HOOPLIFE", cap, 0.12); d, _ = ARCHIVO.text("HOOPLIFE", 520, 290, cap, 0.12)
        save(f"A-kolamball-horizontal-{tn}.svg", svg(int(520 + w + 110), 460, kolam_ball(250, 230, 128, t) + f'<path d="{d}" fill="{t["ink"]}"/>', t["bg"]))


# ================= B  COURT H =================
def court_h(cx, cy, Hh, t):
    """Top-down court = H. Stem width = court sideline band, crossbar = half-court line, centre circle with a red ball dot; the two keys
    (lanes) with free-throw circles sit at the top and bottom inside the stems, so it reads as a court at large sizes and an H at small sizes."""
    s = Hh / 200.0; sw = 9 * s; W2 = 66 * s; Hh2 = 100 * s       # half width, half height
    ink = t["ink"]; o = []
    stem = 26 * s
    o.append(f'<rect x="{cx - W2:.2f}" y="{cy - Hh2:.2f}" width="{stem:.2f}" height="{2 * Hh2:.2f}" fill="{ink}"/>')
    o.append(f'<rect x="{cx + W2 - stem:.2f}" y="{cy - Hh2:.2f}" width="{stem:.2f}" height="{2 * Hh2:.2f}" fill="{ink}"/>')
    o.append(f'<rect x="{cx - W2:.2f}" y="{cy - sw / 2:.2f}" width="{2 * W2:.2f}" height="{sw:.2f}" fill="{ink}"/>')
    rc = 20 * s
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rc:.2f}" fill="none" stroke="{ink}" stroke-width="{sw:.2f}"/>')
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rc * 0.42:.2f}" fill="{t["red"]}"/>')
    lw = 6 * s; kw = 15 * s; kh = 30 * s; inner_l, inner_r = cx - W2 + stem, cx + W2 - stem
    for sgn in (-1, 1):                                            # keys + free-throw half circles + three-point arcs
        yb = cy + sgn * Hh2; yk = yb - sgn * kh
        o.append(f'<path d="M{cx - kw:.2f},{yb:.2f} V{yk:.2f} H{cx + kw:.2f} V{yb:.2f}" fill="none" stroke="{ink}" stroke-width="{lw:.2f}"/>')
        pass
        ar = (inner_r - inner_l) / 2 - 6 * s; ya = yb - sgn * 10 * s
        o.append(f'<path d="M{cx - ar:.2f},{yb:.2f} V{ya:.2f} A{ar:.2f},{ar * 0.95:.2f} 0 0 {1 if sgn > 0 else 0} {cx + ar:.2f},{ya:.2f} V{yb:.2f}" fill="none" stroke="{ink}" stroke-width="{lw:.2f}"/>')
    return "".join(o)


def direction_b():
    for tn, t in THEMES.items():
        W = H = 1200
        save(f"B-courth-mark-{tn}.svg", svg(W, H, court_h(W / 2, H / 2, 640, t), t["bg"]))
        cap = 92; track = 0.30; w = ARCHIVO.width("HOOPLIFE", cap, track); d, _ = ARCHIVO.text("HOOPLIFE", (W - w) / 2, 930, cap, track)
        body = court_h(W / 2, 470, 470, t) + f'<path d="{d}" fill="{t["ink"]}"/>' + tagline(W / 2, 1005, 22, t)
        save(f"B-courth-stacked-{tn}.svg", svg(W, H, body, t["bg"]))


# ================= C  FAMILY LINK (interlocked OO) =================
def direction_c():
    for tn, t in THEMES.items():
        W, H = 1800, 520; cap = 200; track = 0.05
        yb = 360
        # two rings replace O O: same stroke weight as the letters, interlocked like chain links (centre distance 0.74 cap)
        stroke = cap * 0.22; rr = cap * 0.40; outer = rr + stroke / 2; link = cap * 0.55
        wH = ARCHIVO.adv("H", cap); wP = ARCHIVO.width("PLIFE", cap, track); sp = track * cap + cap * 0.06
        w = wH + sp + 2 * outer + link + sp + wP; x0 = (W - w) / 2
        dH, _ = ARCHIVO.text("H", x0, yb, cap); o1x = x0 + wH + sp + outer; o2x = o1x + link
        dP, _ = ARCHIVO.text("PLIFE", o2x + outer + sp, yb, cap, track); d = dH + " " + dP; oy = yb - cap / 2
        gap = cap * 0.05
        ring = lambda x, col, m="": f'<circle cx="{x:.2f}" cy="{oy:.2f}" r="{rr:.2f}" fill="none" stroke="{col}" stroke-width="{stroke:.2f}"{m}/>'
        clip_top = f'<clipPath id="ct{tn}"><rect x="0" y="0" width="{W}" height="{oy:.2f}"/></clipPath>'
        clip_bot = f'<clipPath id="cb{tn}"><rect x="0" y="{oy:.2f}" width="{W}" height="{H}"/></clipPath>'
        knock = lambda x, clip: (f'<rect width="{W}" height="{H}" fill="#fff"/><g clip-path="url(#{clip})"><circle cx="{x:.2f}" cy="{oy:.2f}" r="{rr:.2f}" '
                                 f'fill="none" stroke="#000" stroke-width="{stroke + 2 * gap:.2f}"/></g>')
        masks = (f'<mask id="m2{tn}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">{knock(o1x, "ct" + tn)}</mask>'   # ring 1 passes OVER ring 2 at the top
                 f'<mask id="m1{tn}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">{knock(o2x, "cb" + tn)}</mask>')  # ring 2 passes OVER ring 1 at the bottom
        rings = ring(o1x, t["ink"], f' mask="url(#m1{tn})"') + ring(o2x, t["red"], f' mask="url(#m2{tn})"')
        clip_top += clip_bot + masks; clip_bot = ""
        body = f'<defs>{clip_top}{clip_bot}</defs><path d="{d}" fill="{t["ink"]}"/>' + rings + tagline(W / 2, yb + 95, 26, t)
        save(f"C-familylink-wordmark-{tn}.svg", svg(W, H, body, t["bg"]))
        # mark only (avatar / favicon): the two rings centred on a square, scaled up
        k = 1200 / (2 * outer + link) * 0.72; tx = 600 - (o1x + o2x) / 2 * k; ty = 600 - oy * k
        save(f"C-familylink-mark-{tn}.svg", svg(1200, 1200, f'<defs>{clip_top}</defs><g transform="translate({tx:.2f},{ty:.2f}) scale({k:.4f})">{rings}</g>', t["bg"]))


if __name__ == "__main__":
    direction_a(); direction_b(); direction_c()
    print("written", len(list(OUT.glob("*.svg"))), "files")
