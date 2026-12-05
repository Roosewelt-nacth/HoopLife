"""Soundtrack for the song version: the user's track (Not Like Us, slow edit; music/not_like_us_slow.mp3, kept out of git) from
song 4.604 s to 37.384 s, plus the film's own sound effects (heartbeats, whistle, ball bounces, sneaker squeaks, floodlight
strikes, ticks). Effects are authored in FILM time and moved to video time through warp.txt, so they land on the same frames as
the picture. Only non-tonal effects are used, so nothing clashes with the song's key. Output: out/hooplife-song-mix.wav (48 kHz).
The final loudness (-14 LUFS) is set by ffmpeg when muxing."""
import os, subprocess
import numpy as np
from scipy import signal
from score_lib import SR, T, env, lp, hp, bp, Mix, thump, whoosh, tick, shimmer, impulse

HERE = os.path.dirname(os.path.abspath(__file__))
WP = [tuple(map(float, p.split(':'))) for p in open(os.path.join(HERE, 'warp.txt')).read().split(',')]
S0, DUR = WP[0][0], WP[-1][0] - WP[0][0]
def V(f):                                            # film time -> video time
    for (s0, f0), (s1, f1) in zip(WP, WP[1:]):
        if f <= f1: return s0 + (s1 - s0) * (f - f0) / (f1 - f0) - S0
    return WP[-1][0] - S0

m = Mix(DUR)
def add(x, f, g, pan=0.0, send=.25): m.add(x, V(f), g, pan, send)
def heartbeat(f, g=1.0):
    add(thump(72, 38, .26, False), f, .95 * g, 0, .12); add(lp(np.random.default_rng(1).standard_normal(int(.05 * SR)), 300) * .4, f, .5 * g, 0, .1)
    m.add(thump(88, 46, .2, False), V(f) + .17, .6 * g, 0, .12)
def bounce(f, g=1.0, pan=0.0):
    add(thump(150, 62, .16, True), f, .8 * g, pan, .15)
    t = T(.22); ring = (np.sin(2 * np.pi * 540 * t) + .45 * np.sin(2 * np.pi * 1180 * t) + .2 * np.sin(2 * np.pi * 1730 * t)) * np.exp(-t * 26)
    add(ring * env(len(t), .001, .05), f, .14 * g, pan, .3)
def squeak(f, g=1.0, pan=0.0, up=True):
    d = .13; t = T(d); fr = np.linspace(2300, 3500, len(t)) if up else np.linspace(3400, 2500, len(t)); fr = fr * (1 + .02 * np.sin(2 * np.pi * 45 * t))
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(fr) / SR); add(bp(x * env(len(t), .01, .05), 1800, 6000), f, .32 * g, pan, .25)
def whistle(f, d=.42, g=1.0):
    t = T(d); tr = 1 + .5 * np.sin(2 * np.pi * 32 * t); fr = 2900 * (1 + .012 * np.sin(2 * np.pi * 32 * t))
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * tr + .25 * bp(np.random.default_rng(5).standard_normal(len(t)), 2500, 4500); add(x * env(len(t), .015, .08), f, .11 * g, .15, .35)
def clunk(f, g=1.0, pan=0.0):                        # floodlight contactor + the lamp striking (noise burst + low knock)
    n = int(.09 * SR); x = bp(np.random.default_rng(int(f * 100)).standard_normal(n), 600, 5000) * np.exp(-np.arange(n) / (n * .12))
    add(x, f, .32 * g, pan, .45); add(thump(120, 70, .12, True), f, .45 * g, pan, .3)
    n2 = int(.9 * SR); hum = bp(np.random.default_rng(9).standard_normal(n2), 90, 260) * env(n2, .02, .5) * (1 + .3 * np.sin(2 * np.pi * 7 * np.arange(n2) / SR))
    add(hum, f + .02, .05 * g, pan, .3)
def crash(f, dur=2.2, g=1.0):
    n = int(dur * SR)
    for s, p in ((31, .2), (32, -.2)): add(hp(np.random.default_rng(s).standard_normal(n), 3000) * np.exp(-np.arange(n) / (n * .22)), f, .12 * g, p, .5)
def swell(f_end, dur, g=1.0):
    n = int(dur * SR); x = bp(np.random.default_rng(41).standard_normal(n), 1500, 9000) * (np.linspace(0, 1, n) ** 3); m.add(x, V(f_end) - dur, .22 * g, 0, .6)

# intro (song is quiet): the heartbeats in the dark, the whistle
for i, b in enumerate([0.625, 1.25, 1.5625, 1.875]): heartbeat(b, .85 + .1 * i); add(tick(.02, 1800, 10 + i), b, .09, -.4, .1)
whistle(2.0)
for k, f in enumerate([2.0, 2.08, 2.1, 2.16, 2.24, 2.3, 2.32, 2.4, 2.45, 2.48, 2.5, 2.55, 2.6]): add(tick(.025, 4200 + 300 * (k % 4), 20 + k), f, .2, -.6 + .1 * k, .25)
add(whoosh(1.2, 260, 3800, 7, k=24), 3.6, .3, 0, .35)
for f in (4.45, 4.62, 4.7): add(tick(.03, 3000, int(f * 100)), f, .32, 0, .2)
heartbeat(4.0, .6); heartbeat(4.5, .7); swell(5.0, 1.0, 1.0)
# the pulse on the drop
add(thump(88, 32, 1.1, True), 5.0, .6, 0, .2); bounce(5.0, .8); crash(5.0, 1.8, .7)
for k in range(4): add(tick(.02, 5200, 70 + k), 5.45 + k * .06, .1, .3, .15)
# the name: one click per letter
add(whoosh(.6, 2400, 380, 13), 7.0, .24, 0, .3)
for i in range(7): add(tick(.03, 2600 + 250 * i, 90 + i), 7.55 + i * .1, .22, -.45 + i * .15, .3)
# the system: a shutter tick on every cut, sneakers
for j in range(7): add(tick(.012, 9000, 300 + j), 10.0 + .5 * j, .12, 0, .05)
squeak(11.0, 1.0, -.3); squeak(11.62, .8, .3, False); squeak(12.5, .9, .2); squeak(12.75, .7, -.2, False)
# centre court: the ball falls, hits the heartbeat, the floodlights strike on the beats
add(whoosh(.5, 1800, 500, 21), 13.5, .2, -.2, .3); bounce(14.0, 1.0); add(thump(95, 40, .6, True), 14.0, .4, 0, .2)
clunk(14.0, 1.0, -.4); clunk(14.5, .9, .4); clunk(15.0, .7, 0)
# one family: heartbeats in the wave
heartbeat(16.0, .9); heartbeat(17.0, .9)
add(whoosh(.9, 300, 4200, 15, k=28), 18.25, .26, 0, .4)
for k in range(6): add(tick(.02, 3800, 400 + k), 19.2 + k * .25, .12, -.2 + .08 * k, .2)
# the final heartbeat at the instant the song falls silent, the logo over the break
add(thump(84, 30, 1.6, True), 21.0, 1.25, 0, .25); bounce(21.0, 1.0); crash(21.0, 2.8, 1.0)
heartbeat(22.0, 1.1)
for i in range(8): add(tick(.025, 2400 + 220 * i, 120 + i), 22.6 + i * .06, .16, -.5 + i * .14, .35)
add(shimmer(1.2, 800, 2600, 11), 23.2, .06, 0, .7); heartbeat(24.0, .55)
# the stamp on the re-entry
bounce(25.0, .9); add(thump(100, 44, .5, True), 25.0, .6, 0, .2)

# effects bus: dry + a short room
ir = impulse(.6, 1.6, 3)
wet = np.stack([signal.fftconvolve(m.wet[c], ir[c])[: m.n] for c in (0, 1)])
fx = m.dry * .9 + wet * .7

# the song excerpt (decoded exactly from S0)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(HERE, 'music', 'not_like_us_slow.mp3'), '-ss', f'{S0:.4f}', '-t', f'{DUR:.4f}',
                      '-f', 's16le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
song = np.frombuffer(raw, '<i2').reshape(-1, 2).T.astype(np.float64) / 32768
song = np.pad(song, ((0, 0), (0, max(0, m.n - song.shape[1]))))[:, : m.n]
fo = int(.35 * SR); song[:, -fo:] *= np.linspace(1, 0, fo) ** 2                  # end fade on the last two beats
FXG = float(os.environ.get('FXG', 1.4))
y = song * .8 + fx * FXG
y = np.tanh(y * 1.1) / np.tanh(1.1); y *= .89 / max(np.abs(y).max(), 1e-9)
out = os.path.join(HERE, 'out', 'hooplife-song-mix.wav')
import wave
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1).T * 32767).astype('<i2').tobytes())
# check: effect level vs the song around each key hit (dB, 120 ms windows)
def lv(x, t): i = int(t * SR); return 20 * np.log10(np.sqrt(np.mean(x[:, i:i + int(.12 * SR)] ** 2)) + 1e-9)
for name, f in [('heartbeat 0.625', .625), ('whistle', 2.0), ('drop', 5.0), ('squeak', 11.0), ('ball hit', 14.0), ('clunk 2', 14.5), ('heartbeat 16', 16.0), ('final hit', 21.0), ('heartbeat 22', 22.0), ('stamp', 25.0)]:
    t = V(f); print(f'{name:16s} video {t:6.2f}s  song {lv(song * .8, t):6.1f} dB  fx {lv(fx * FXG, t):6.1f} dB')
print('wrote', out, f'{DUR:.2f}s')
