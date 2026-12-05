# Round 13 - B1 LIVE (plan, awaiting the user's OK)

**Idea:** the approved B1 stays exactly as it is (ball, seams forming the H, red heartbeat as the crossbar; checkpoint untouched).
What changes is that the heartbeat becomes *alive*: it is generated from real data each time it is used, so every player, game
and post has its own pulse, while the ball and H keep the logo instantly recognisable. Shown in the presentation language of the
user's 5 references: tiny mark, grainy glowing black/red/ash field, monospace metadata in the corners.

Rules that keep it one brand: the pulse always keeps B1's grammar (flat in, small bump, tall spike up, deep spike down, small bump,
flat out), stays inside the seams, same red, same stroke. The master pulse (HL-000) is used whenever there is no data.

Style frames: `frames/1_master.png`, `frames/2_players.png` (sample names), `frames/3_gameday_story.png` (sample score).

## Proposed system (to build after approval)
1. Logo kit: B1 master unchanged + a micro version for 16-32 px; dark / light / red / mono colourways.
2. Pulse generator the user can run: jersey no. + name, or quarter scores -> SVG + PNG (so the team makes new pulses themselves).
3. Templates: post 4:5, story 9:16, game-day result, roster card, event poster, sticker, jersey back/sleeve pulse.
4. Motion: 3 s sting - a monitor sweep draws the pulse across the ball, then HOOPLIFE + tagline; a per-player version.
5. Typography + metadata rules: JetBrains Mono labels (HL-number / date / place), grain-glow backgrounds generated, never photos.

## B1 PREMIUM (2026-12-05, user: "make the logo look and feel premium and aesthetic")
Same B1 structure, more craft (`src/make_premium.py`, files `files/prem-*`):
- P1 REFINED: one lighter weight (9 vs 12), every seam meets the rim, the equator is one continuous line (white seam -> red heartbeat -> white seam, flat joins), rounded seam ends inside.
- P2 CONTRAST: heavy rim, fine seams, the heartbeat slightly bolder than the seams (watch-dial / engraved feel).
- P3 SOLID: solid disc, seams cut out, red heartbeat on the disc with a cut halo (badge / stamp feel).
- Wordmark: Outfit Light, wide tracking, the refined ball as the second O with its rim exactly one letter-stem wide.
- Small sizes (`frames/8_small_size_test.png`): at 20-32 px the thin P1/P2 lose the red pulse; use P3 (or the original weight) for avatars/favicons, P1/P2 from ~64 px up.
- Tried and dropped: seams stopping short of the rim (read as a clock, not a ball); the studio emboss tool (its purple grid is off-brand).
