"""Measures the song: tempo, beat grid (fitted), RMS per second, strong onsets. Writes music/song_analysis.json."""
import json, sys, numpy as np, librosa
from pathlib import Path
HERE = Path(__file__).resolve().parent
y, sr = librosa.load(HERE / "music" / "not_like_us_slow.mp3", sr=22050, mono=True)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time", tightness=120)
bt = np.array(beats); n = np.arange(len(bt)); p = np.polyfit(n, bt, 1)
res = bt - np.polyval(p, n)
on = librosa.onset.onset_strength(y=y, sr=sr); ot = librosa.times_like(on, sr=sr)
rms = librosa.feature.rms(y=y)[0]; rt = librosa.times_like(rms, sr=sr)
sec = [float(20 * np.log10(rms[(rt >= s) & (rt < s + 1)].mean() + 1e-9)) for s in range(int(len(y) / sr))]
lo = librosa.feature.rms(y=librosa.effects.preemphasis(y, coef=-0.95))[0]
pk = librosa.util.peak_pick(on, pre_max=20, post_max=20, pre_avg=40, post_avg=40, delta=on.std() * 2, wait=20)
out = {"tempo_est": float(np.atleast_1d(tempo)[0]), "period": float(p[0]), "phase": float(p[1]), "fit_resid_ms_med": float(np.median(np.abs(res)) * 1000),
       "beats": [round(float(b), 3) for b in bt], "rms_db_per_s": [round(v, 1) for v in sec], "strong_onsets": [round(float(ot[i]), 3) for i in pk]}
(HERE / "music" / "song_analysis.json").write_text(json.dumps(out), encoding="utf-8")
print("tempo", round(out["tempo_est"], 2), "period", round(p[0], 4), "bpm_fit", round(60 / p[0], 2), "resid ms", round(out["fit_resid_ms_med"], 1), "beats", len(bt))
print("rms/s:", " ".join(f"{i}:{v:.0f}" for i, v in enumerate(sec)))
print("strong onsets (first 60):", out["strong_onsets"][:60])
