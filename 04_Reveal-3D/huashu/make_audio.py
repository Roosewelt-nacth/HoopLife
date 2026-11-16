"""Original sound design for the 10 s reveal, synced to the animation timeline (same times as src-reveal.html). Writes reveal.wav"""
import numpy as np, wave, os
SR = 44100; T = 10.0; N = int(SR * T); rng = np.random.default_rng(7)
out = np.zeros(N)
def tt(d): return np.arange(int(SR * d)) / SR
def put(t0, x, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(x));
    if i < N: out[i:j] += g * x[:j - i]
def env(n, a=0.005, r=0.2):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na); nr = max(1, min(n, int(r * SR))); e[-nr:] *= np.linspace(1, 0, nr); return e
def noise(d, lo=None, hi=None):
    x = rng.standard_normal(int(SR * d)); X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo: m *= f > lo
    if hi: m *= f < hi
    return np.fft.irfft(X * m, len(x))
def thump(t0, f0=110, g=0.9, d=0.22):
    t = tt(d); fr = f0 * (1 - 0.45 * t / d); put(t0, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 16) * g)
def blip(t0, f, g=0.35, d=0.28):
    t = tt(d); put(t0, (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9) * g)
def whoosh(t0, d, g=0.35, lo=300, hi=5000):
    x = noise(d, lo, hi); n = len(x); e = np.sin(np.linspace(0, np.pi, n)) ** 2; put(t0, x / np.abs(x).max() * e * g)
def scratch(t0, d, g=0.18):                     # chalk: bandpassed noise with a stroke-speed flutter
    x = noise(d, 2500, 9000); n = len(x); flut = 0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 9 * np.arange(n) / SR)); put(t0, x / np.abs(x).max() * flut * env(n, 0.03, 0.1) * g)

for a, b in [(0.35, 1.4), (1.2, 2.0), (1.9, 3.4), (3.0, 4.5)]: scratch(a, b - a)         # the play draws itself
whoosh(0.0, 1.0, 0.3, 200, 2500); thump(0.1, 70, 0.6, 0.4)                               # the ninja rises, puff
whoosh(3.55, 0.7, 0.35, 500, 6000)                                                         # the pass
thump(4.25, 60, 1.0, 0.45); blip(4.27, 220, 0.3, 0.5)                                      # ball lands and becomes the O
PENT = [392, 440, 523, 587, 659, 784]
for i in range(6): t0 = 4.3 + i * 0.17; thump(t0 + 0.55, 90, 0.5, 0.2); blip(t0 + 0.05, PENT[i], 0.3)   # letters grow
k = 4.3 + 0.2
while k < 6.2: thump(k, 100, 0.55, 0.18); k += 1 / 2.2                                     # dribble: floor hits
thump(6.2 + 0.45, 80, 0.4, 0.25); whoosh(6.2 + 0.95, 1.2, 0.3, 400, 3500)                  # crouch, jump, ball flight
whoosh(8.35, 0.35, 0.5, 4000, 14000)                                                       # swish through the net
blip(8.4, 1250, 0.5, 0.5); thump(8.4, 140, 0.5, 0.2)                                       # rim ping
for j, f in enumerate([784, 1047]): blip(8.52 + j * 0.1, f, 0.38, 0.6)                    # +2
pad = sum(np.sin(2 * np.pi * f * tt(1.7)) for f in (196, 247, 294)) * env(int(SR * 1.7), 0.5, 0.9) * 0.07; put(8.0, pad)   # tagline pad
for b in np.arange(0, T, 0.6): thump(b, 48, 0.12, 0.3)                                     # quiet pulse underneath (the heartbeat)
out *= np.concatenate([np.linspace(0, 1, int(0.05 * SR)), np.ones(N - int(0.05 * SR))]); out[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR))
out = np.tanh(out * 0.9) / np.tanh(0.9); out = out / np.abs(out).max() * 0.85
w = wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reveal.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close(); print("wrote reveal.wav")
