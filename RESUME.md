# RESUME: where we stopped (updated 2026-12-07; sections 1-7 date from 2026-12-04, read section 9 FIRST, it overrides them)

Read `CLAUDE.md` first (standing rules, brand, how to work with the user), then this file. This file covers only the **website work done in December 2026** and what is next.

## 1. What the user wants right now
A **professional, elegant, premium website** for HoopLife Community (Chennai basketball club) to show **Lawrance** for approval. The user's feedback, in order:
1. First version copied batclub.in too closely ("literal copy"). Redesigned as the "Playbook" layout (A+C direction).
2. Latest: **"The assets are all not nice. Download everything, go through it, pick what is good. No filters. Make it pretty and professional. The site looks vague, simple and moderate. Make it elegant and premium."**
   -> **This is NOT done yet.** The live draft still uses the filtered footage and the simple layout.

## 2. Facts to use in copy (confirmed by the user)
- HoopLife is **entirely a basketball club, not a run club**. Use game, session, court, hoops, open court. Never "run", "distance", "trail".
- **Lawrance** = bearded man, backwards cap, grey tee, black shorts with a small white cross, in event-1 clip `IMG_6370` (user confirmed). He must be the face in videos and backgrounds. Match people only by clothing from confirmed clips, never by face; ask the user to confirm other clips.
- **Next game: Sunday 6 Dec 2026, Mogappair.** Time and court still to be announced (WhatsApp group will say).
- **Rs 30 per head** from now on; 100% goes to **basketball shoes for local students**. (Found in the community WhatsApp group.)
- Events so far: **Event 1** = Diwali rooftop game (clips `IMG_63xx`, `IMG_84xx`, 4K). **Event 2** = 22 Nov 2026, Pallavaram school/college campus (clips `IMG_67xx`, `IMG_68xx`, `IMG_86xx`, 1080p).
- WhatsApp community invite (public, used for Join buttons): https://chat.whatsapp.com/B7XhpDapRdiH39FPcTeoAs
- Instagram: https://www.instagram.com/lawrance_hooplife
- Contact email: **unknown**, do not invent one.

## 3. Footage (Google Drive, public folders, videos only, no photos)
- Event 1: https://drive.google.com/drive/folders/118_8bWY6VfAYSHCjlcKbwYNAZOPG3O6P (59 .MOV)
- Event 2: https://drive.google.com/drive/folders/18JIvxGAPQrr1Vrz9Hqv6w1cVOqQG5ri_ (45 .MOV)
- All iPhone HEVC, mostly vertical. **Group shots (best material):** event 1 `IMG_6501` (4K landscape full squad, ~3 s), `IMG_6386` / `IMG_6367` / `IMG_6408` (players lined up); event 2 `IMG_6847` (whole crowd, 1080p landscape), `IMG_8663` (squad line-up), `IMG_6841` (crowd). **Lawrance portraits:** `IMG_6370` (frames around 1 s, 5 s, 22.5 s); `IMG_6424` (holding the ball) and `IMG_6449` are also candidates to confirm.
- Download with `pip install gdown`, `gdown.download_folder(url, skip_download=True)` lists IDs, then `gdown.download(id=..., output=...)`. Some very long clips fail (`ev1 IMG_8441, 8445, 8447, 8448`); they look like empty-court shots, skip them.
- **Disk is tight (about 7 GB free)**: download one clip at a time into a scratch folder, extract frames with ffmpeg (`imageio_ffmpeg.get_ffmpeg_exe()`), then delete the video. Do not keep originals. All earlier scratch files were deleted on 2026-12-04.
- Candidate-picking tip: ranking by sharpness alone picks empty courts. Use face detection. **OpenCV 5 has no `CascadeClassifier`**: install `opencv-python-headless==4.10.0.84` and `numpy<2` with `pip install --target <dir>` and add it to `sys.path`. Keep one best frame per clip, then review contact sheets by eye.
- Honest quality note: the footage is phone video; the pale-blue court and white sky look flat against a black/red brand. Natural colour (no heavy filter) on dark panels with big type is the plan. Many students and children appear: **ask Lawrance for consent before wide sharing**. Signage ("VELS KALAALAYA") and jersey names appear in event 2; avoid or crop. Spider-Man-style masks appear in event 2 (skip for the site).

## 4. What exists in the repo
- `12_Site/index.html` + `12_Site/media/`: the current **draft v2 "Playbook"** (left rail with numbered plays, dashed route lines, corner brackets on a vertical hero video, sections: Tip-off, Game plan, The squad (group photos for both events), Rs 30 shoe fund, Film room, FAQ, Join). Fonts: Oswald (italic caps), Inter, Permanent Marker. Palette: `#0A0A0A` bg, red `#D7262E`, ash `#8A8D91`, text `#F4F4F2`. `?static=1` forces reveal states for screenshots.
- `docs/draft/`: a **copy** of the same site, served by GitHub Pages at **https://roosewelt-nacth.github.io/HoopLife/draft/** (live since 2026-12-04, commit `290748b`). To update: re-copy `12_Site/index.html` and `12_Site/media` into `docs/draft/`, commit, push.
- The media in the draft is **graded** (low saturation, grain, vignette). The user said the assets are "not nice", so replace them with natural-colour picks.
- Preview: `python -m http.server 8765` at the repo root (config `hooplife-preview` in `.claude/launch.json`, git-ignored), page `http://localhost:8765/12_Site/index.html`.
- Not changed: the older showcase at https://roosewelt-nacth.github.io/HoopLife/ and `11_Draft/` (the earlier black/red/ash homepage draft).

## 5. Next steps (in order)
1. Re-download all clips one by one, sample frames, run face detection, build contact sheets of the best frames per event, **show the user** the shortlist (they asked "show me the best picks"; a first partial sheet of event 1 was shown). Ask the user to confirm Lawrance frames.
2. Re-download only the chosen clips at full quality; make **ungraded** stills (and short clips, H.264, CRF 20-23, 1080 wide, no grain) for the site.
3. Redesign `12_Site/index.html` as **elegant and premium**: refined type (e.g. a serif/display pairing with Inter), more white space, thin hairlines, large photography with dark panels, restrained red accent, subtle motion, polished hero, proper gallery for both events' group photos. Keep basketball wording, Rs 30 shoe-fund story, Mogappair date. Verify at 1440 and 375 px in the browser pane.
4. Copy to `docs/draft/`, commit, push, give the user the link for Lawrance.
5. Open questions for the user or Lawrance: Mogappair time/court, beginner-friendly yes/no, under-18 policy, founder bio, real contact email, consent for faces, wordmark choice, original mask for merch.

## 6. Git and accounts
- Commit as **`roosewelt-nacth`** (check `git log -3 --format="%an %ae"`). Add the Co-Authored-By line the session asks for. Never `git add -A` blindly (large files are git-ignored on purpose).
- Pushing needs the GitHub account **Roosewelt-nacth**. This PC has three `gh` logins (MercylinPreethi, Roosewelt-nacth, AjGroups2026). If a push gives 403, run `gh auth switch --user Roosewelt-nacth`. At the end of the last session the active account was Roosewelt-nacth.
- Do not publish new things or delete anything without being asked. Pushing to the existing repo was explicitly requested for the draft.

## 7. How to start in another Claude account
1. Open the folder `C:\Users\amduser2\Desktop\Austin\HoopLife-Community` in Claude Code (or `git pull` / clone https://github.com/Roosewelt-nacth/HoopLife.git elsewhere).
2. Say: **"Read CLAUDE.md and RESUME.md and continue from step 5.1."**
3. The new account has no memory of this chat; these two files are the memory.

## 8. Logo rounds 10-11 (2026-12-05, built in a video-studio session)
- The user said the earlier marks (B1 etc.) are already done by them and must NOT influence new work: start fresh, unique, eye-catching. `01_Logos/round9-premium/` was built on B1 and is **superseded** (the user may delete it).
- **round10-fresh/** (`src/make_fresh.py`, board `png/HoopLife-Fresh-Logos.png`): A KOLAM BALL (basketball drawn as a kolam: dots, one line, four petals, red top dot; small version for <100 px; sting `png/A-kolamball-sting.mp4` 4.5 s, frames checked), B COURT H (court from above = H; reads at 24 px), C FAMILY LINK (OO as interlocked rings; tiny notch at mid-height still visible).
- **round11-experimental/** (after the user's 5 minimal-mark references, copies in `video-studio/01_references/logo-refs/`): X1 FIVE (five figures round one red ball; turns to mush below ~48 px, needs a simplified avatar cut), X2 SHOT H (crossbar = shot arc, ball released past the stem), X3 HL STEP (H and L share a stem, slanted bar, ball on the L foot). SVGs in `files/` (white/black/mono), grainy glow posters in `posters/` (`src/make_posters.py`).
- Nothing committed or published. Lawrance has not seen any of it.
- **round12-unseen/** (2026-12-05; concepts checked against every earlier round so none repeats pulse/heartbeat, shot clock, scoreboard, bounce, kolam, court-H, rings, figures): Y1 COURTPRINT (fingerprint made of three-point arcs, red ball as the core; "every player leaves a mark"; turns to texture below ~64 px, needs a simplified avatar), Y2 UNDER THE RIM (hoop and net seen from directly below at the swish, red ball in the centre; reads at 24 px), Y3 TALLY (chalk tally of five, the fifth stroke flies on as the red ball; reads at 24 px). Source `src/make_r12.py`, posters `posters/`, overview + small-size test in `png/_*.png`. Not committed, not shown to Lawrance.
- **round13-b1-live/** (2026-12-05, user asked to update the FINALIZED logo B1 into something usable across the whole project, in the style of the references): concept "B1 LIVE" - B1 unchanged; then B1 PREMIUM (refined P1/P2/P3 + Outfit Light wordmark, see PLAN.md), the red heartbeat generated from data (player number + name, game scores); style frames in `frames/`, plan in `PLAN.md`, awaiting the user's OK before the full system is built. Checkpoint folder not touched.
- **round13-b1-live/reveal/** (2026-12-05): the user picked **P1 (main) + P3 (small sizes)**. Logo reveal film "The court has a pulse" (20 s, 1080x1920, 60 fps, original synthesised score): heartbeat -> FIBA court -> court lines become the ball -> the pulse -> wordmark -> system (paper, P3, size ladder, avatar, centre court, jersey, poster) -> one family -> resolve. `film.html` (render(t)), `rec.cjs`, `score.py`, `prep.py`, `STORYBOARD.md`, `CAPTIONS.md`; outputs `out/hooplife-reveal.mp4` (+ `-silent`). Rebuild: `node rec.cjs video out/master.mp4 60` then the ffmpeg lines in STORYBOARD. Not posted, not shown to Lawrance yet.
- **reveal v2** (2026-12-05): cut to the user's song (Kendrick Lamar "Not Like Us", slow edit; `reveal/music/`, git-ignored) via `warp.py` (91.5 bpm; pulse on the drop 9.849 s, final heartbeat when the song goes silent 30.828 s, stamp on the re-entry 36.073 s; 32.8 s video) + new centre-court hero shot (`floor.js`, WebGL night street court, painted P3, ball drop, floodlights). Outputs `out/hooplife-reveal-song.mp4` (+ `-silent`); v1 files renamed `v1-original-score_*`. Song licence: only via Instagram in-app music on a personal/creator account; not for YouTube/ads.
  - State at the end of 2026-12-05: v2 is the deliverable (`out/hooplife-reveal-song.mp4` + `-silent`); not yet shown to Lawrance, nothing committed. Not built: centre-court directions B (arena projection-mapping) and C (top-down shadows). Audio not checked by ear. Song = Instagram in-app only (see `reveal/CAPTIONS.md`). `score.py` (original score) still matches the v1 20 s timeline, not the v2 film (DUR 26): an original-score v2 needs re-timing. Rebuild steps in `reveal/STORYBOARD.md`.
- **Intro reel v3 + brand pack (2026-12-06):** user asked to remove "Chennai", add "EST. 2026", raise quality/realism, and collect every promo asset in one folder for a Drive link to Lawrance. `round13-b1-live/reveal/film.html`: all four CHENNAI lines now read EST. 2026 (corners, bottom-right, system line, resolve line); realism helpers (`ball3d` leather ball with seams/pebble/rim light, `jersey` knit tee with folds/collar/hems, `bloom` on the neon court); `floor.js` renders at 2x supersampling with 4096 textures, bump normals and Blinn-Phong sheen. Backups `reveal/out/v3chk/*_v2_backup.*`; the v2 videos are in `reveal/out/v2_previous/`. Pack: `13_Brand/pack/make_pack.py` (+ `README.txt`) builds `17_Brand-Pack/` (git-ignored): logos SVG/PNG, profile pictures, icons, banners, brand sheet + OFL fonts, intro reel, six GAME DAY reels (with-song + silent HQ + covers), carousels, 6 Dec posters, photos, caption drafts. Not uploaded anywhere; the user shares it via Drive themself. Posters and caption hashtags still mention Chennai (only the intro reel was asked).

## 9. Latest state (2026-12-06/07): READ THIS FIRST, it supersedes sections 1-5
**Live draft site** https://roosewelt-nacth.github.io/HoopLife/draft/ . Source `12_Site/index.html`, published copy `docs/draft/index.html` (copy after every edit; both CRLF, edit with Python byte edits). The site is no longer the "Playbook" in section 4: it is a premium black/red/paper single page (Instrument Serif + Inter + JetBrains Mono, Lenis smooth scroll, `.rv` reveals, `?static=1`). Sections: hero (graded crowd photo), Next game, numbers, **Every game, one family** (ring carousel of 5 group photos, `#car`), Give (Rs 30 shoe fund), Founder, FAQ, Join, floating dock.

**Done and pushed (as roosewelt-nacth):** `fbf5726` posters, `a026e8e` logo rounds, `0210272`/`5cc5ebe` single hero Join button, `be92b94` graded photos (`photos/`), `428ac45` carousel, `5aa0d25` event content hides after 9 pm IST.

**Done but NOT committed/pushed yet (ask the user, then push `12_Site/index.html` + `docs/draft/index.html`):**
- Join buttons (top bar, join section, dock) now go to Instagram **https://www.instagram.com/hooplife.squad/** ("Follow on Instagram"). The user typed `hooplife.sqaud`; I checked and `hooplife.squad` is the real page (57 followers, "Est. 2026"). WhatsApp now lives only in the FAQ ("How do I get updates?", link `https://chat.whatsapp.com/LIKbyd52Dhb7I6k0IN77Vp`).
- Brand collab email in the FAQ "Can my brand partner with HoopLife?": **Lawrancehooplife@gmail.com** (user-supplied).
- "Chennai" removed everywhere (title, description, intro, founder line, footer). Top bar says **Est. 2026**. The clock still shows IST. The site is not city-restricted.
- **Event slide auto-updates:** `EVENTS=[{date,time,place,map}]` at the top of the script (before Lenis). The page picks the first event not yet ended (ends 9 pm IST, `EVENT_END_HOUR`), fills date/place/time/map/countdown/hero chips/FAQ, shows "Game day / Today" on the day, and removes all `data-ev` elements after the last event. To add a game, add one line. Tested with a faked clock for the 9 pm removal; rollover to a second event not tested. Time is still `'TBA'`.

**Other work this stretch (all local, see folders):**
- `14_Poster/` (committed): player-tracker poster and event-first "big date" poster (feed 4:5 + story 9:16), two QR codes. Method also saved in `video-studio/00_knowledge/POSTER_PLAYBOOK.md`.
- `15_Pitch/` (uncommitted): retainer pitch demo + 7-slide general deck (red accent, sample prices Website Care Rs 4,000/8,000/15,000; Content Rs 18,000/35,000/65,000; contact placeholder). Two retainers: Website by AJ Software Solutions, Digital marketing by Alven Studio. Waiting for the user's contact details, terms, final prices and extra ideas before the final PDF.
- `16_Photos/` (uncommitted): `grade.py` "natural clean" grade, originals, graded set, before/after sheet.
- Asset share folder (outside the repo, 58 files, 40 MB): `C:\Users\amduser2\Desktop\Austin\HoopLife-Assets-for-Lawrance` (B1 logo SVG/PNG, photos, posters, videos, palette/fonts, QR codes, read-me). Not zipped yet; the user shares via Drive. A bigger separate pack exists at `17_Brand-Pack/` (section 8).

**Conflicting facts to settle with the user:** venue is **Sholinganallur** on the site and posters (section 2 says Mogappair, older); event time still TBA; WhatsApp invite links differ (section 2 `B7XhpDapRdiH39FPcTeoAs` vs site `LIKbyd52Dhb7I6k0IN77Vp`; the site one is in use); Maps link target never verified; "free, beginner-friendly" unconfirmed; pitch prices are samples. Photos show minors (user said guardians agreed). Posters and `17_Brand-Pack` captions still say Chennai.

**Not mine, left alone (uncommitted from another session):** `.gitignore`, `01_Logos/round13-b1-live/reveal/{CAPTIONS.md,STORYBOARD.md,film.html,floor.js}`, `13_Brand/pack/`.

**Standing rules that matter:** approve before building, ask before every push, commit only intended files, simple language, sort doubts rather than assume. Commit as roosewelt-nacth with the Co-Authored-By line the session gives.

**Start in a new account:** open `C:\Users\amduser2\Desktop\Austin\HoopLife-Community`, then say: "Read CLAUDE.md and RESUME.md (section 9 first). Push the pending site changes if I say yes, then continue."
