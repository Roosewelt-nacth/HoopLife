"""HoopLife round 11 - EXPERIMENTAL marks (inspired by the user's 5 minimal-mark references: reduction, negative-space cuts,
tiny mark on a grainy glowing field, mono metadata). Marks are original:
  X1 FIVE      five figures hand in hand around one ball (five players, one ball, one family)
  X2 SHOT H    a heavy H sliced by a jump-shot arc; the pieces above the cut lift off, the ball leaves the arc in red
  X3 HL STEP   H and L share one stem; the crossbar is slanted (motion); the ball rests on the L's foot
Outputs: ../files/X*-{white,black,red}.svg (1000x1000, transparent), rendered PNGs in ../png/.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files"; OUT.mkdir(parents=True, exist_ok=True)
RED = "#D7262E"
INKS = {"white": ("#FFFFFF", RED), "black": ("#0B0B0C", RED), "mono-white": ("#FFFFFF", "#FFFFFF"), "mono-black": ("#0B0B0C", "#0B0B0C")}


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{body}</svg>'


# ---------------- X1 FIVE ----------------
def five(ink, red):
    """Five chunky figures, arms out, nearly touching their neighbours: a ring of people around the red ball."""
    c = 500; out = []
    for k in range(5):
        a = math.radians(-90 + 72 * k); ca, sa = math.cos(a), math.sin(a)
        P = lambda r, side=0.0: (c + r * ca - side * sa, c + r * sa + side * ca)
        (x1, y1), (x2, y2) = P(300), P(168)
        out.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{ink}" stroke-width="96" stroke-linecap="round"/>')   # body
        hx, hy = P(392); out.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="56" fill="{ink}"/>')                                    # head
        (ax1, ay1), (ax2, ay2) = P(322, -150), P(322, 150)
        out.append(f'<path d="M{ax1:.1f},{ay1:.1f} Q{P(300)[0]:.1f},{P(300)[1]:.1f} {ax2:.1f},{ay2:.1f}" fill="none" stroke="{ink}" stroke-width="58" stroke-linecap="round"/>')  # arms
    out.append(f'<circle cx="{c}" cy="{c}" r="62" fill="{red}"/>')
    return "".join(out)


# ---------------- X2 SHOT H ----------------
def shot_h(ink, red):
    """H whose crossbar is the jump-shot arc: it rises out of the left stem, crosses to the right stem, and its line carries on
    past the right stem to the red ball (a short gap = the release)."""
    k = 120 / 420 ** 2; arc = lambda x: 420 + k * (x - 820) ** 2          # parabola, apex just past the right stem
    cross = "M" + " L".join(f"{x},{arc(x):.1f}" for x in range(300, 701, 5))
    return (f'<rect x="250" y="220" width="150" height="560" fill="{ink}"/><rect x="600" y="220" width="150" height="560" fill="{ink}"/>'
            f'<path d="{cross}" fill="none" stroke="{ink}" stroke-width="100"/>'
            f'<circle cx="880" cy="{arc(880):.1f}" r="52" fill="{red}"/>')


# ---------------- X3 HL STEP ----------------
def hl_step(ink, red):
    return (f'<rect x="240" y="220" width="140" height="560" fill="{ink}"/>'                    # H left stem
            f'<polygon points="380,488 560,440 560,560 380,608" fill="{ink}"/>'                 # slanted crossbar (rising = motion)
            f'<rect x="560" y="220" width="140" height="560" fill="{ink}"/>'                    # shared stem (H right / L)
            f'<rect x="700" y="660" width="120" height="120" fill="{ink}"/>'                    # L foot
            f'<circle cx="760" cy="580" r="52" fill="{red}"/>')                                  # the ball, resting on the foot


MARKS = {"X1-five": five, "X2-shoth": shot_h, "X3-hlstep": hl_step}

if __name__ == "__main__":
    for name, fn in MARKS.items():
        for tn, (ink, red) in INKS.items():
            (OUT / f"{name}-{tn}.svg").write_text(svg(fn(ink, red)), encoding="utf-8")
    print("written", len(list(OUT.glob("*.svg"))))
