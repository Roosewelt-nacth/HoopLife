"""B1 PREMIUM - the approved B1 redrawn with more craft, same structure (ball, two seams forming the H, top/bottom seams, red
heartbeat as the crossbar). Checkpoint files are not edited. Variants:
  P1 HAIRLINE  lighter monoline, seams stop short of the rim (breathing gaps), crisp mitred heartbeat, flat ends
  P2 CONTRAST  heavier rim, fine seams and pulse (engraved / watch-dial feel)
  P3 SOLID     a solid disc; seams cut through as negative lines, the heartbeat in red on the disc (badge / stamp feel)
Outputs ../files/prem-{P1,P2,P3}-{white,black,mono-white,mono-black}.svg (viewBox -10 -10 220 220)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files"; OUT.mkdir(parents=True, exist_ok=True)
RED = "#D7262E"
INKS = {"white": ("#FFFFFF", RED), "black": ("#0B0B0C", RED), "mono-white": ("#FFFFFF", "#FFFFFF"), "mono-black": ("#0B0B0C", "#0B0B0C")}
PULSE = "58,100 80,100 89.5,72 100,128 110.5,100 142,100"          # B1's heartbeat
SEAMS = ("M41,41 C64,76 64,124 41,159", "M159,41 C136,76 136,124 159,159", "M100,16 V58", "M100,142 V184")
SEAMS_CUT = ("M34,30 C64,76 64,124 34,170", "M166,30 C136,76 136,124 166,170", "M100,0 V58", "M100,142 V200")   # run past the disc edge


def body(ink, red, rim, sw, psw, r=84):
    """Every seam meets the rim (it stays a basketball). The equator is ONE line: white seam -> red heartbeat -> white seam,
    joined with flat (butt) ends so the colour change is seamless; seam ends inside the ball are rounded."""
    seams = f'<path d="M100,16 V58" stroke-linecap="round"/><path d="M100,184 V142" stroke-linecap="round"/>' + "".join(f'<path d="{d}"/>' for d in SEAMS[:2])
    return (f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="{ink}" stroke-width="{rim}"/>'
            f'<g fill="none" stroke="{ink}" stroke-width="{sw}">{seams}'
            f'<path d="M14,100 H58" stroke-width="{psw}"/><path d="M142,100 H186" stroke-width="{psw}"/></g>'
            f'<polyline points="{PULSE}" fill="none" stroke="{red}" stroke-width="{psw}" stroke-linejoin="round" stroke-linecap="butt"/>')


def p1(ink, red, tag):                     # REFINED: one lighter weight, everything aligned
    return body(ink, red, 9, 9, 9)


def p2(ink, red, tag):                     # CONTRAST: heavy rim, fine seams, the heartbeat a touch bolder than the seams
    return body(ink, red, 15, 5.5, 7.5, r=82)


def p3(ink, red, tag):                     # SOLID: disc, seams cut out, red heartbeat on the disc with a cut halo
    sw = 6.5
    cut = "".join(f'<path d="{d}" stroke="black" stroke-width="{sw}" fill="none" stroke-linecap="round"/>' for d in SEAMS_CUT)
    cut += f'<path d="M0,100 H58" stroke="black" stroke-width="{sw}"/><path d="M142,100 H200" stroke="black" stroke-width="{sw}"/>'
    cut += f'<polyline points="{PULSE}" fill="none" stroke="black" stroke-width="{sw + 8}" stroke-linejoin="round"/>'
    m = f'<mask id="{tag}m"><rect x="-10" y="-10" width="220" height="220" fill="white"/>{cut}</mask>'
    return (f'<defs>{m}</defs><circle cx="100" cy="100" r="88" fill="{ink}" mask="url(#{tag}m)"/>'
            f'<polyline points="{PULSE}" fill="none" stroke="{red}" stroke-width="{sw + 1.5}" stroke-linejoin="round" stroke-linecap="butt"/>')


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 220 220" width="880" height="880">{body}</svg>'


MARKS = {"prem-P1": p1, "prem-P2": p2, "prem-P3": p3}

if __name__ == "__main__":
    for name, fn in MARKS.items():
        for tn, (ink, red) in INKS.items():
            (OUT / f"{name}-{tn}.svg").write_text(svg(fn(ink, red, name.replace("-", "") + tn.replace("-", ""))), encoding="utf-8")
    # the original B1 at the same size, for side-by-side comparison only (copied geometry, checkpoint untouched)
    b1 = ('<g fill="none" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><circle cx="100" cy="100" r="84" stroke="#FFFFFF"/>'
          '<path d="M42,42 C64,76 64,124 42,158" stroke="#FFFFFF"/><path d="M158,42 C136,76 136,124 158,158" stroke="#FFFFFF"/>'
          '<path d="M16,100 H58" stroke="#FFFFFF"/><path d="M142,100 H184" stroke="#FFFFFF"/><path d="M100,16 V60" stroke="#FFFFFF"/>'
          '<path d="M100,140 V184" stroke="#FFFFFF"/><polyline points="58,100 81,100 90,72 100,128 110,100 142,100" stroke="#D7262E"/></g>')
    (OUT / "b1-original-white.svg").write_text(svg(b1), encoding="utf-8")
    print("ok")


# ---------------- wordmark: Outfit Light, wide tracking, the refined ball as the second O ----------------
def wordmark(ink, red, cap=100, track=0.16, ball_k=1.25):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "round10-fresh" / "src"))
    import make_fresh as MF
    F = MF.Font(MF.FONTDIR / "_static" / "Outfit-Light.ttf")
    stem = 0.106 * cap; D = ball_k * cap                          # ball outer diameter
    R = stem * 168 / (D - stem)                                    # stroke (in ball units) that renders exactly one stem wide
    s = D / (168 + R); x = 0.0; base = cap * 1.4; parts = []
    for i, ch in enumerate("HOOPLIFE"):
        if i == 2:
            bx = x + 0.05 * cap; by = base - cap / 2 - D / 2
            parts.append(f'<g transform="translate({bx - (16 - R / 2) * s:.2f},{by - (16 - R / 2) * s:.2f}) scale({s:.4f})">{body(ink, red, R, R * 0.6, R * 0.85)}</g>')
            x += D + 0.07 * cap + track * cap
        else:
            parts.append(f'<path d="{F.glyph(ch, x, base, cap)}" fill="{ink}"/>'); x += F.adv(ch, cap) + track * cap
    W = x - track * cap
    return "".join(parts), W, base + 0.6 * cap


if __name__ == "__main__":
    for tn, (ink, red) in INKS.items():
        b, W, H = wordmark(ink, red)
        (OUT / f"prem-word-{tn}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 0 {W + 60:.0f} {H:.0f}" width="{(W + 60) * 2:.0f}" height="{H * 2:.0f}">{b}</svg>', encoding="utf-8")
    print("wordmarks ok")
