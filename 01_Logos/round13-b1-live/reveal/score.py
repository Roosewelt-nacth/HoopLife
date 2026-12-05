"""Original soundtrack for the HoopLife logo reveal (20 s, 120 bpm, D minor). No samples, no third-party music: every sound is
synthesised (numpy/scipy) and placed on an event of film.html. Sound palette = the brand idea: heartbeats that double as ball
bounces, a referee whistle, sneaker squeaks, a street boom-bap groove. Output: out/hooplife-score.wav (48 kHz stereo).
Helpers in score_lib.py (copied from AJ-Groups-Website/reels/audio/score.py)."""
import os
import numpy as np
from score_lib import SR, T, env, lp, hp, bp, Mix, pad, pluck, bell, marimba, sub, thump, whoosh, tick, shimmer, chord, hz, master, write_wav

DUR = 20.0
m = Mix(DUR)
B = .5                                            # one beat at 120 bpm


# ---------------- sound palette ----------------
def heartbeat(t0, g=1.0):                         # lub-dub
    m.add(thump(72, 38, .26, False), t0, .95 * g, 0, .12); m.add(lp(np.random.default_rng(1).standard_normal(int(.05 * SR)), 300) * .4, t0, .5 * g, 0, .1)
    m.add(thump(88, 46, .2, False), t0 + .17, .6 * g, 0, .12)

def bounce(t0, g=1.0, pan=0.0):                   # a basketball on concrete: thud + the ball's short metallic ring
    m.add(thump(150, 62, .16, True), t0, .8 * g, pan, .15)
    t = T(.22); ring = (np.sin(2 * np.pi * 540 * t) + .45 * np.sin(2 * np.pi * 1180 * t) + .2 * np.sin(2 * np.pi * 1730 * t)) * np.exp(-t * 26)
    m.add(ring * env(len(t), .001, .05), t0, .16 * g, pan, .3)

def squeak(t0, g=1.0, pan=0.0, up=True):         # sneaker on the court
    d = .13; t = T(d); f = np.linspace(2300, 3500, len(t)) if up else np.linspace(3400, 2500, len(t))
    f = f * (1 + .02 * np.sin(2 * np.pi * 45 * t)); x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    m.add(bp(x * env(len(t), .01, .05), 1800, 6000), t0, .1 * g, pan, .25)

def whistle(t0, d=.42, g=1.0):                    # referee whistle: ~2.9 kHz with the pea's trill and breath
    t = T(d); trill = 1 + .5 * np.sin(2 * np.pi * 32 * t); f = 2900 * (1 + .012 * np.sin(2 * np.pi * 32 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * trill + .25 * bp(np.random.default_rng(5).standard_normal(len(t)), 2500, 4500)
    m.add(x * env(len(t), .015, .08), t0, .12 * g, .15, .35)

def kick(t0, g=1.0): m.add(thump(110, 46, .42, True), t0, .9 * g, 0, .05)
def hat(t0, g=1.0, pan=.25): m.add(tick(.04, 7000, int(t0 * 100)), t0, .2 * g, pan, .1)
def clap(t0, g=1.0):
    n = int(.18 * SR); x = bp(np.random.default_rng(int(t0 * 10)).standard_normal(n), 900, 3800) * np.exp(-np.arange(n) / (n * .16))
    m.add(x, t0, .34 * g, -.1, .35)
def bass(t0, note, dur=.45, g=1.0):
    t = T(dur); f = hz(note); x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 3.0) * env(len(t), .005, .08)
    m.add(lp(x, 900), t0, .55 * g, 0, .05)
def crash(t0, dur=2.2, g=1.0):
    n = int(dur * SR)
    for s, p in ((31, .2), (32, -.2)): m.add(hp(np.random.default_rng(s).standard_normal(n), 3000) * np.exp(-np.arange(n) / (n * .22)), t0, .13 * g, p, .5)
def reverse_swell(t1, dur, g=1.0):
    n = int(dur * SR); x = bp(np.random.default_rng(41).standard_normal(n), 1500, 9000) * (np.linspace(0, 1, n) ** 3)
    m.add(x, t1 - dur, .26 * g, 0, .6)


# ---------- 0-2 s: heartbeats in the dark (each one also a bounce), resting -> game on ----------
m.add(pad(chord(['D2', 'A2']), 2.4, a=1.2, r=.8, bright=420), 0.0, .35, 0, .4)
for i, tb in enumerate([0.55, 1.12, 1.55, 1.86]):
    heartbeat(tb, .8 + .1 * i); m.add(tick(.02, 1800, 10 + i), tb, .1, -.4, .1)        # monitor blip
    m.add(bell(hz('A5'), .5, 3.0), tb, .05, .3, .3)
whistle(1.98)
# ---------- 2-3.6 s: the court draws (pen ticks), low drone ----------
m.add(pad(chord(['D2', 'A2', 'F3']), 3.0, a=.8, r=.8, bright=650), 2.0, .4, 0, .5)
for k, t0 in enumerate([2.0, 2.08, 2.1, 2.16, 2.24, 2.3, 2.32, 2.4, 2.45, 2.48, 2.5, 2.55, 2.6]): m.add(tick(.025, 4200 + 300 * (k % 4), 20 + k), t0, .22, -.6 + .1 * k, .25)
for i, n in enumerate(['D5', 'F5', 'A5']): m.add(pluck(hz(n), .9, 1.5, 6), 2.5 + i * .5, .13, -.3 + i * .3, .5)
m.add(shimmer(1.0, 500, 1600), 2.8, .07, 0, .6)                                       # dimension labels
# ---------- 3.6-5 s: the dive, lines lock, riser into the drop ----------
m.add(whoosh(1.2, 260, 3800, 7, k=24), 3.6, .34, 0, .35)
for t0 in (4.45, 4.62, 4.7): m.add(tick(.03, 3000, int(t0 * 100)), t0, .35, 0, .2); m.add(pluck(hz('D6'), .3, 2.0, 9), t0, .07, .2, .3)
reverse_swell(5.0, 1.1, 1.1); heartbeat(4.0, .55); heartbeat(4.5, .65)
# ---------- 5 s: THE PULSE (drop) ----------
m.add(thump(88, 32, 1.3, True), 5.0, 1.2, 0, .22); m.add(sub(hz('D1'), 1.8, .005, 1.4), 5.0, .7, 0, 0)
bounce(5.0, 1.0); crash(5.0, 2.0, .8)
m.add(bell(hz('D6'), 2.6, 1.2), 5.0, .2, -.2, .8); m.add(bell(hz('A6'), 2.2, 1.4), 5.02, .1, .3, .8)
m.add(pad(chord(['D3', 'A3', 'C4', 'F4', 'A4']), 1.8, a=.2, r=.9, bright=2000), 5.0, .3, 0, .6)
for k in range(4): m.add(tick(.02, 5200, 70 + k), 5.45 + k * .06, .1, .3, .15)        # spec labels
heartbeat(6.0, .45)
# ---------- 6.5-9 s: the name, one marimba note per letter ----------
m.add(whoosh(.6, 2400, 380, 13), 6.5, .26, 0, .3)
for i, n in enumerate(['D5', 'F5', 'A5', 'C6', 'D6', 'F6', 'A6']): m.add(marimba(hz(n), .7), 7.05 + i * .1, .2, -.45 + i * .15, .4)
m.add(pad(chord(['D3', 'F3', 'A3', 'C4', 'E4']), 2.6, a=.5, r=1.0, bright=1500), 6.9, .24, 0, .55)
m.add(shimmer(.8, 700, 2200, 4), 8.0, .06, 0, .6); heartbeat(8.5, .5)
reverse_swell(9.0, .5, .7)
# ---------- 9-15.5 s: the system + one family (the groove; a cut on every beat) ----------
roots = {9: 'D2', 11: 'A#1', 13: 'G1', 15: 'A1'}
for b in range(13):                                # 9.0 .. 15.0
    t0 = 9.0 + b * B; bar = [k for k in roots if k <= t0][-1]; pos = b % 4
    if pos in (0, 2): kick(t0)
    if pos == 1 and b % 8 == 5: kick(t0 + .25, .7)  # boom-bap ghost kick
    if pos in (1, 3): clap(t0)
    bass(t0, roots[bar] if pos != 3 else {'D2': 'F2', 'A#1': 'C2', 'G1': 'A#1', 'A1': 'C#2'}[roots[bar]], .45, .9)
    m.add(tick(.012, 9000, 300 + b), t0, .12, 0, .05)                                   # shutter on each cut
for k in range(26): hat(9.0 + k * .25 + (.03 if k % 2 else 0), .9 if k % 2 else 1.0, .25 if k % 2 else -.25)
for t0, nm in ((9.0, ['D3', 'A3', 'C4', 'F4']), (11.0, ['A#2', 'F3', 'A3', 'D4']), (13.0, ['G2', 'D3', 'A#3', 'F4']), (15.0, ['A2', 'E3', 'G3', 'C#4']))[:4]:
    m.add(pad(chord(nm), 2.1, a=.3, r=.6, bright=1300), t0, .17, 0, .5)
squeak(10.0, 1.0, -.3); squeak(10.62, .8, .3, False); bounce(11.5, .7, .1); squeak(12.0, .9, .2); squeak(12.25, .7, -.2, False)
for k, n in enumerate(['A5', 'C6', 'D6', 'F6']): m.add(pluck(hz(n), .5, 1.6, 8), 10.5 + k * .125, .07, -.3 + .2 * k, .4)     # size ladder
heartbeat(13.5, .8); heartbeat(14.5, .8)                                                   # the wave through the family
for t0, n in ((13.5, 'D5'), (14.25, 'F5'), (15.0, 'A5')): m.add(bell(hz(n), 1.6, 1.6), t0, .12, 0, .7)
m.add(whoosh(.9, 300, 4200, 15, k=28), 15.25, .3, 0, .4); reverse_swell(16.5, 1.2, 1.2)
# ---------- 16-20 s: resolve, the last heartbeat ----------
for k in range(5): m.add(tick(.02, 3800, 400 + k), 16.0 + k * .1, .14, -.2 + .1 * k, .2)  # the rim and seams redraw
m.add(thump(84, 30, 1.6, True), 16.5, 1.25, 0, .25); m.add(sub(hz('D1'), 3.2, .005, 2.4), 16.5, .72, 0, 0)
bounce(16.5, .9); crash(16.5, 2.8, 1.0)
m.add(pad(chord(['D3', 'A3', 'E4', 'F4', 'A4', 'C5']), 3.6, a=.25, r=2.0, bright=2500), 16.5, .38, 0, .7)
m.add(bell(hz('D6'), 3.4, 1.0), 16.5, .2, -.2, .85); m.add(bell(hz('A6'), 3.0, 1.2), 16.52, .11, .3, .85)
heartbeat(17.0, .9)
for i, n in enumerate(['D5', 'F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'A6']): m.add(marimba(hz(n), .6), 17.6 + i * .06, .14, -.5 + i * .14, .4)
m.add(shimmer(1.2, 800, 2600, 11), 18.2, .08, 0, .7); m.add(bell(hz('F5'), 2.4, 1.4), 18.2, .1, 0, .8)
heartbeat(19.0, .35)

y = master(m, -16.0, fade_in=.02, fade_out=1.0)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'hooplife-score.wav')
os.makedirs(os.path.dirname(out), exist_ok=True); write_wav(out, y)
win = int(.05 * SR); e = np.array([np.sqrt(np.mean(y[:, i:i + win] ** 2)) for i in range(0, y.shape[1] - win, win)])
print('wrote', out, f'rms {20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9):.1f} dBFS, peak {np.abs(y).max():.2f}')
print('loudest 50 ms windows (s):', sorted([round(i * .05, 2) for i in np.argsort(e)[-6:]]))
