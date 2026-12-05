"""Film-to-song time map. The film is authored at 120 bpm (one beat = 0.5 s); the song (Not Like Us, slow edit) runs at 91.5 bpm
(fitted beat 0.6556 s, see song_map.py). Film 0..5 s = the song's last 8 quiet beats before the drop (song 4.604 .. 9.849);
from film 5.0 every film beat is one song beat: the pulse hits on the drop (9.849), the final heartbeat on the instant the music
falls silent (film 21.0 = song 30.828, 32 beats later), the logo resolves over the 8-beat break, the stamp lands on the re-entry
(film 25.0 = song 36.073) and the video ends two beats later. Writes warp.js (for film.html) and warp.txt (WARP env for rec.cjs)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
a = json.loads((HERE / "music" / "song_analysis.json").read_text())
P, ph = a["period"], a["phase"]
beat = lambda k: ph + k * P                       # song grid
E = 15                                            # grid index of the drop (9.849 s)
pts = [(beat(E - 8), 0.0)] + [(beat(E + j), 5.0 + 0.5 * j) for j in range(0, 43)]   # film 5.0 .. 26.0
(HERE / "warp.js").write_text("window.WARP = " + json.dumps([[round(s, 4), f] for s, f in pts]) + ";\n", encoding="utf-8")
(HERE / "warp.txt").write_text(",".join(f"{s:.4f}:{f}" for s, f in pts), encoding="utf-8")
print("song", round(pts[0][0], 3), "->", round(pts[-1][0], 3), "video", round(pts[-1][0] - pts[0][0], 3), "s; drop", round(beat(E), 3),
      "silence", round(beat(E + 32), 3), "re-entry", round(beat(E + 40), 3))
