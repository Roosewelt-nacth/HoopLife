# HoopLife — logo reveal film "THE COURT HAS A PULSE"

Marks: **P1 Refined** (hero) and **P3 Solid** (small sizes, avatars), Outfit Light wordmark with the ball as the second O.
Built like the Alven Studio launch film: `film.html` draws every frame through `window.__render(t)`, `rec.cjs` records it frame by
frame, `score.py` writes an original soundtrack placed on the film's own events (no samples, no third-party music).

Format: 1080x1920, 60 fps, 20 s, 120 bpm (one beat = 0.5 s; 120 bpm is also a heart rate in the middle of a game).
Palette: black #0B0B0C, red #D7262E, ash #8E8C88, paper #EDEBE7. Type: JetBrains Mono (metadata), wordmark as glyph paths.
Look: the references' language (grain, soft glow fields, tiny mono corner labels), hairline construction lines.

## Idea
The mark is a basketball whose seams make an H and whose crossbar is a heartbeat. The film says it literally:
**the court becomes the ball, and the heartbeat makes it HoopLife.** Purpose: one court, one family, Chennai street basketball.

| # | Time | Scene | What happens | Sound |
|---|---|---|---|---|
| 1 | 0.0-2.0 | Heartbeat in the dark | Black. A red ECG trace sweeps across; four heartbeats that speed up (resting -> game on). Mono: `HL-00 / RESTING`, then `120 BPM` | lub-dub heartbeats that double as ball bounces; whistle at 2.0 |
| 2 | 2.0-3.6 | The court | A FIBA court (28 x 15 m) draws in hairline ash with dimension labels; the red line rests on the halfway line | pen ticks, low drone |
| 3 | 3.6-5.0 | The court becomes the ball | Camera dives to centre court: centre circle -> rim, halfway line -> equator, three-point lines swing in -> side seams, the two keys collapse -> top/bottom seams | rising whoosh, ticks as each line locks |
| 4 | 5.0-6.5 | The pulse | On the downbeat the flat red line beats into the B1 heartbeat = the H's crossbar. Shock ring, afterglow, hairlines thicken to P1 weight. Spec labels | big kick + sub (the drop), bell |
| 5 | 6.5-9.0 | The name | The mark shrinks into the wordmark's O slot; H O P L I F E rise letter by letter, tracking closes | one marimba note per letter |
| 6 | 9.0-13.0 | The system | One cut per beat: P1 on glow field / P1 on paper / P3 solid / size ladder (P1 -> P3 under 64 px) / profile avatar / centre-court paint / jersey chest / reference-style poster | groove: kick, clap, hats, sneaker squeaks |
| 7 | 13.0-16.0 | One family | A grid of P3 marks; a heartbeat wave passes through them; lines EVERY DRIBBLE. / EVERY HEARTBEAT. / ONE FAMILY.; the grid collapses into one ECG line | groove, rising swell |
| 8 | 16.0-20.0 | Resolve | Glow field; P1 + wordmark + ONE COURT. ONE FAMILY. + mono corners; one last heartbeat at 17.0; slow push-in; hold | final hit, bell, heartbeat, tail |

## v2 (2026-12-05): cut to the user's song + new centre-court hero shot
- Song: Kendrick Lamar "Not Like Us" (slow edit), supplied by the user, copied to `music/` (git-ignored; original left in Downloads).
  Measured (`song_map.py`): 91.5 bpm, fitted beat 0.6556 s (median error 8 ms); the beat drops in at 9.849 s, falls silent
  exactly 32 beats later (30.828 s) and returns 8 beats after that (36.073 s).
- `warp.py` maps film time to song time: film 0-5 s = the 8 quiet beats before the drop; from film 5.0 one film beat (0.5 s) =
  one song beat. Pulse on the drop, every system cut on a beat, the final heartbeat on the instant the song goes silent, the
  logo over the break, a P3 stamp on the re-entry. Video = song 4.604-37.384 s = 32.78 s.
- Film timeline (film seconds, DUR 26): pulse 5-7, name 7-10, system 10-13.5 (7 cuts), **centre court 13.5-15.5**, family
  15.5-19, resolve 19-25 (hit 21.0), stamp 25-26.
- Centre court (`floor.js`, WebGL): night street court through a real perspective camera; procedural asphalt (aggregate,
  cracks, stains), worn FIBA lines, **P3 painted 3.5 m wide in the centre circle** with worn paint and sneaker scuffs, the
  heartbeat as red neon (emissive layer); the ball drops onto the heartbeat on beat 2 (shock ring), floodlights strike on beats
  2/3/4 with a flicker, haze beams, crane up to top view.
- Sound: `score_song.py` = the song + the film's non-tonal effects (heartbeats, whistle, bounces, squeaks, floodlight clunks,
  ticks) placed through the same warp.
- Rebuild: `python song_map.py; python warp.py; WARP=$(cat warp.txt) node rec.cjs video out/master_song.mp4 60; python score_song.py;`
  then mux with `-af loudnorm=I=-14:TP=-1.5`. v1 (20 s, original score) files are kept in `out/` with the prefix `v1-original-score_`.

## Rebuild
`python prep.py` (once) -> `node rec.cjs video out/master.mp4 60` (~5 min; puppeteer-core borrowed from `AJ-Groups-Website/reels/rec`, or set PUPPETEER) -> `python score.py` -> mux:
`ffmpeg -i out/master.mp4 -i out/hooplife-score.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 256k -movflags +faststart out/hooplife-reveal.mp4`.
Contact sheet: `node rec.cjs sheet out/chk/s.jpg 1,5,9,13`. Note: the final heartbeat sits on the grid at 16.5 s (not 16.55 as first drafted).

## Deliverables
`out/hooplife-reveal.mp4` (with the score), `out/hooplife-reveal-silent.mp4`, `out/hooplife-score.wav`, contact sheet, `CAPTIONS.md`.
Nothing is posted or sent anywhere; Lawrance approves.
