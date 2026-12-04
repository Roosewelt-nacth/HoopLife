# RESUME: where we stopped (written 2026-12-04)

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
