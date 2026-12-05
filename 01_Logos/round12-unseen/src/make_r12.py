"""HoopLife round 12 - concepts not used in any earlier round (checked: no heartbeat/pulse, shot clock, scoreboard, bounce,
kolam, court-H, rings, figures, B1 ball).
  Y1 COURTPRINT   a fingerprint whose ridges are three-point arcs; the core is the centre circle with the red ball.
                  "Every player leaves a mark." Identity + the court itself.
  Y2 UNDER THE RIM the hoop seen from directly below at the moment of a swish: rim, the net's diamond mesh closing in
                  like an aperture, the red ball in the middle. A view nobody draws.
  Y3 TALLY        chalk tally of five (four strokes + the cross stroke) = five on court, every game counted; the cross
                  stroke flies on as a shot and ends in the red ball.
Outputs ../files/{Y1,Y2,Y3}-{white,black,mono-white,mono-black}.svg (1000x1000, transparent)."""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files"; OUT.mkdir(parents=True, exist_ok=True)
RED = "#D7262E"
INKS = {"white": ("#FFFFFF", RED), "black": ("#0B0B0C", RED), "mono-white": ("#FFFFFF", "#FFFFFF"), "mono-black": ("#0B0B0C", "#0B0B0C")}


def svg(body, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000"><defs>{defs}</defs>{body}</svg>'


# ---------------- Y1 COURTPRINT ----------------
def courtprint(ink, red, tag="cp"):
    """Fingerprint built from court arcs: inner ridges are closed loops round the core (red ball); outer ridges are three-point
    lines (arc over the top, straight legs) that end where the base ridges begin; base ridges sweep across like a thumb's base."""
    cx, cy, sw, gap = 500, 400, 17, 40
    clip = f'<clipPath id="{tag}c"><ellipse cx="500" cy="520" rx="320" ry="420"/></clipPath>'
    parts, R = [], lambda k: 30 + gap * k
    yb = cy + 70
    for k in range(1, 5):                                               # closed loops round the core
        r = R(k)
        d = f"M{cx - r},{yb} L{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy} L{cx + r},{yb} A{r},{r} 0 0 1 {cx - r},{yb} Z"
        dash = f' stroke-dasharray="{0.58 * (2 * 70 + 2 * math.pi * r):.0f} 30 9999"' if k == 3 else ""   # one ridge ending
        parts.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{sw}"{dash}/>')
    lo = yb + R(4) + gap                                                # where the base ridges start
    for k in range(5, 12):                                              # three-point lines, legs end above the base
        r = R(k); end = lo - 22 + (6 if k % 2 else -14)
        parts.append(f'<path d="M{cx - r},{end} L{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy} L{cx + r},{end + (10 if k % 3 == 0 else 0)}" '
                     f'fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')
    for j in range(7):                                                  # base ridges
        y = lo + 18 + gap * j; bow = 26 - 3 * j
        parts.append(f'<path d="M150,{y + bow} Q500,{y - bow} 850,{y + bow}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')
    core = f'<circle cx="{cx}" cy="{cy + 34}" r="22" fill="{red}"/>'
    return f'<g clip-path="url(#{tag}c)">{"".join(parts)}</g>{core}', clip


# ---------------- Y2 UNDER THE RIM ----------------
def under_rim(ink, red, tag="ur"):
    """Directly below the hoop: thick rim, then the net as a regular diamond lattice narrowing to the bottom loop, ball inside."""
    c = 500; rings = [400, 330, 268, 214, 168]; n = 14; out = []
    pts = [[(c + r * math.cos(math.pi / n * (i % 2) + 2 * math.pi * k / n - math.pi / 2),
             c + r * math.sin(math.pi / n * (i % 2) + 2 * math.pi * k / n - math.pi / 2)) for k in range(n)] for i, r in enumerate(rings)]
    for i in range(len(rings) - 1):
        for k in range(n):
            a = pts[i][k]; nb = [pts[i + 1][k], pts[i + 1][(k - 1) % n]] if i % 2 == 0 else [pts[i + 1][k], pts[i + 1][(k + 1) % n]]
            out += [f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" for b in nb]
    net = f'<path d="{" ".join(out)}" fill="none" stroke="{ink}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    bottom = f'<circle cx="{c}" cy="{c}" r="{rings[-1]}" fill="none" stroke="{ink}" stroke-width="12"/>'
    rim = f'<circle cx="{c}" cy="{c}" r="{rings[0]}" fill="none" stroke="{ink}" stroke-width="52"/>'
    ball = f'<circle cx="{c}" cy="{c}" r="128" fill="{red}"/>'
    return rim + net + bottom + ball, ""


# ---------------- Y3 TALLY ----------------
def tally(ink, red, tag="tl"):
    xs = [270, 400, 530, 660]; out = []
    for i, x in enumerate(xs):
        tilt = (-1) ** i * 6                                             # hand-made: strokes lean a little, not machine-equal
        out.append(f'<path d="M{x - tilt},{290 + 8 * (i % 2)} L{x + tilt},{720 - 10 * (i % 2)}" stroke="{ink}" stroke-width="66" stroke-linecap="round"/>')
    out.append(f'<path d="M190,690 L790,330" stroke="{ink}" stroke-width="58" stroke-linecap="round"/>')     # the fifth stroke
    out.append(f'<circle cx="868" cy="283" r="50" fill="{red}"/>')                                              # ...flies on as the ball
    return "".join(out), ""


MARKS = {"Y1-courtprint": courtprint, "Y2-underrim": under_rim, "Y3-tally": tally}

if __name__ == "__main__":
    for name, fn in MARKS.items():
        for tn, (ink, red) in INKS.items():
            body, defs = fn(ink, red)
            (OUT / f"{name}-{tn}.svg").write_text(svg(body, defs), encoding="utf-8")
    print("written", len(list(OUT.glob("*.svg"))))
