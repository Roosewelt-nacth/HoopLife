"""HoopLife round 13 - B1 LIVE (concept demo). The approved B1 mark stays as it is (ball, seams forming the H, red heartbeat as
the crossbar); the idea is that the heartbeat is ALIVE: it is generated from real data each time it is used, so every player,
game and post gets its own pulse while the logo stays recognisable.
  master  = the B1 pulse exactly (checkpoint geometry, untouched)
  player  = pulse from a player's jersey number + name
  game    = pulse from a game's quarter scores
Geometry copied from 01_Logos/CHECKPOINT-v2-Basketball-B1/files/icon-b1-*.svg (viewBox -10 -10 220 220). The checkpoint is not edited.
Outputs ../files/*.svg"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files"; OUT.mkdir(parents=True, exist_ok=True)
RED, INK, BLACK = "#D7262E", "#FFFFFF", "#0B0B0C"
B1_PULSE = [(58, 100), (81, 100), (90, 72), (100, 128), (110, 100), (142, 100)]


def ball(pulse_pts, ink=INK, red=RED, sw=12):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in pulse_pts)
    return (f'<g fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="100" cy="100" r="84" stroke="{ink}"/>'
            f'<path d="M42,42 C64,76 64,124 42,158" stroke="{ink}"/><path d="M158,42 C136,76 136,124 158,158" stroke="{ink}"/>'
            f'<path d="M16,100 H58" stroke="{ink}"/><path d="M142,100 H184" stroke="{ink}"/>'
            f'<path d="M100,16 V60" stroke="{ink}"/><path d="M100,140 V184" stroke="{ink}"/>'
            f'<polyline points="{pts}" stroke="{red}"/></g>')


def pulse_from(values, vmax):
    """Keeps the heartbeat grammar of B1 (flat lead-in, small P bump, tall R up, deep S down, small T bump, flat out) and
    lets the data set each height: values -> (p, R, S, t). B1 itself is p=0, R=28, S=28, t=0."""
    v = (list(values) + [0, 0, 0, 0])[:4]; k = lambda x, lo, hi: lo + (hi - lo) * min(1.0, x / vmax)
    p, R, S, t = k(v[0], 2, 10), k(v[1], 14, 30), k(v[2], 14, 30), k(v[3], 2, 10)
    return [(58, 100), (66, 100), (71, 100 - p), (76, 100), (83, 100), (90, 100 - R), (100, 100 + S), (108, 100),
            (115, 100 - t), (122, 100), (142, 100)]


def player_pulse(number, name):
    vals = [int(d) for d in str(number)] + [(ord(c) - 64) % 10 for c in name.upper() if c.isalpha()][:3]
    return pulse_from([v + 1 for v in vals], 10)


def game_pulse(quarters):
    return pulse_from(quarters, max(quarters))


def svg(body, w=220, h=220, vb="-10 -10 220 220", bg=None):
    r = f'<rect x="-10" y="-10" width="220" height="220" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w * 4}" height="{h * 4}">{r}{body}</svg>'


DEMO = {"master": B1_PULSE,
        "player-07-arun": player_pulse(7, "ARUN"), "player-23-rahul": player_pulse(23, "RAHUL"), "player-11-meera": player_pulse(11, "MEERA"),
        "player-04-kavin": player_pulse(4, "KAVIN"), "player-30-divya": player_pulse(30, "DIVYA"),
        "game-18-22-15-25": game_pulse([18, 22, 15, 25]), "game-12-27-20-9": game_pulse([12, 27, 20, 9])}

if __name__ == "__main__":
    for name, pts in DEMO.items():
        (OUT / f"live-{name}-white.svg").write_text(svg(ball(pts)), encoding="utf-8")
        (OUT / f"live-{name}-black.svg").write_text(svg(ball(pts, ink=BLACK)), encoding="utf-8")
    print("written", len(DEMO) * 2)
