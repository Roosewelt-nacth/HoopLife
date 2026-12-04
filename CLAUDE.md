# HoopLife Community: guide for Claude (read this first)

Last updated: 2026-11-16. This file lets a new Claude session on a different account pick up exactly where the last one stopped. Memory from the old account does NOT carry over, so the important parts of it are copied here.

> **Latest work (Dec 2026): read `RESUME.md` right after this file.** It has the website redesign status, footage notes and next steps.

## 1. What this project is
- **HoopLife Community** is a basketball community in **Chennai**, led by **Lawrance** (Instagram `@lawrance_hooplife`, about 72K followers; planned handle for the brand: `@hooplife.community`, check it is free before claiming).
- The **user** is the community's admin/creative helper. They do not code. Lawrance is the client and approves everything before it is used.
- Goals: a professional brand, site, merch, intro/reels and socials that attract **sponsors and promoters** and earn revenue long term.
- Brand basics: colours originally black `#0B0B0C`, red `#D7262E`, gold `#C9A24A`, white `#F4F4F2`. Language: English + Tanglish. Tagline: **One court. One family.** Bio lines from Lawrance's page: "Hoops | Fitness | Lifestyle", "Passion -> Purpose -> Content", "DM for Collaborations". His public bio carries a WhatsApp group link (used for the Join buttons).
- Original target launch in the brief was 24 Nov 2026. The new site is NOT ready for that yet (see section 6).

## 2. How to work with this user (standing rules)
1. **Coaching mode (newest rule, 2026-11-12).** The user wants to learn creative thinking and visual editing. **They do the work, you guide and review.** Give a brief, references, a small exercise, then review what they made with specific feedback (what works, max 3 fixes, one next experiment). Explain *why* before *how*. Do not produce their final pieces unless they explicitly ask. Their level: "comfortable"; time: about 5 h a week; tools they want: Canva, CapCut, Figma, Photopea.
2. **Approve before building.** Propose short options with a recommendation and wait for a yes before creating files. Small fixes they directly ask for are fine.
3. **Quality bar.** Flat, childish, canvas-drawn placeholder art is rejected ("childish to the max"). Say up front what quality is realistically achievable. Never present AI/code art as final if it is rough.
4. **Design taste.** Premium, original, not a copy of any reference. The approved logo is **B1** (basketball seams forming an H with a red heartbeat) and must not be modified in place (checkpoints in `01_Logos/CHECKPOINT-*`). The user rejected cartoon/mascot logos and a ninja inside the logo.
5. **Keep explanations short and plain.** Ask when something is unclear.
6. **Privacy and safety.** Treat user details as private. Instagram pages are read-only: never like, follow, comment, message or log in on their behalf. Do not publish, push to a new place, or delete without being asked.
7. **Git identity:** commit as the repo's existing author (`roosewelt-nacth`, same email as the existing commits; check `git log`). Never commit as anything else. The very first commit has the wrong author; fixing it needs `git commit --amend --reset-author` and a force push, which the user must run themselves.
8. **IP care.** Do not use real player names/logos (the AI sheet had "JAMES"; it was replaced by HOOPLIFE) and avoid copying third-party characters. The mask in the hero art is Spider-Man-style (it is what Lawrance wears in his photos). For merch or a public logo, recommend an **original mask design**.

## 3. Direction right now (supersedes earlier looks)
From the user's Week 1 moodboard (`10_Learning/week-01/previews/moodboard_v2_small.jpg`):
- **Opening shot:** a lone figure in a dark space with red marker scribbles.
- **Mood:** **gritty and street.**
- **Palette:** **black, red, ash grey** (replace the old gold/white). Warm orange/teal photos on the board are outliers.
- **Rule written in `11_Draft/brand-tokens.md`:** 80% order (grid, hairlines, one display font, square corners) and 20% chaos (marker scribbles, grain, overlaps, one handwritten note).
- The earlier "kiddish" look (candy gradients, rounded game UI, toy mascot, swaying figure, three themes) is what the user rejected for the site. The ninja/funko mascot still exists for games and merch, not the front page.

## 4. Folder map and status
| Folder | What it is | Status |
|---|---|---|
| `00_Brand-Research` | brand decisions, Lawrance style notes | reference |
| `01_Logos` | all logo rounds; `CHECKPOINT-v2-Basketball-B1` is approved; `round8-type` = wordmark options (user found them "simple"); wordmark concept "Play Diagram" was liked | logo approved; wordmark open |
| `02_Merch` | ball keychain (3D mockup, STL, jock tag v4), disc keychain, brick ninja | jock tag + keychain approved; STL is 39 MB |
| `03_Mascot` | funko ninja (draft 6), figure, 3v3 / 5v5 / 8-bit games, sculpt package | published on the showcase |
| `04_Intro-v2` | paused "Choose the Court" intro, rejected 2D animatic | paused |
| `04_Reveal-3D` | 3D logo reveal of the "Play Diagram" with funko ninja + Huashu-style shot lists, sound script, review notes (`huashu/`) | **unfinished**: last full render was the blueprint version; final re-record was stopped. `huashu/frames` is git-ignored (65 MB) |
| `05_Intro-v1` | the first intro/outro (13.5 s, eyes/logo) | published on the showcase |
| `05_World` | first walkable court world draft | superseded by `06_Site` |
| `06_Site` | previous site: painted landing hero + walkable "circuit" game (dribbling, tricks, checkpoints, lap timer) + schedule. Built by `build.py` then patch scripts | rejected as "kiddish" for the main site; the circuit lives on in `11_Draft/play.html` |
| `07_Sheet` | pencil character sheet of the funko hooper (shader code reused later) | superseded |
| `08_Hooper` | realistic-proportion character built in Three.js + pencil sheet + `PROMPT-PACK.md` for an AI image tool | reference |
| `09_Refined` | the user's AI-generated design sheet (`ref/ai-reference-sheet.png`) refined for HoopLife: names replaced, IP-safe head studies, cut-outs of both hero figures; script `refine.py` | art is low resolution (1536 px source) |
| `10_Learning` | **the 8-week coaching workbook** (README, week-01 exercise, brief template, swipe file, log, moodboard previews) | active |
| `11_Draft` | **the new professional homepage draft** `home.html`, the game page `play.html`, `brand-tokens.md`, assets | draft v0.1, for the user to critique |
| `docs` | the public showcase (GitHub Pages), built by `tools/build-site.ps1` | live, but only up to the intro video |
| `tools` | `build-site.ps1`, `showcase-index.html`; `tools/skills/` (third-party Huashu skill and ffmpeg shims) is **git-ignored** | local only |
| `CHECKPOINTS` | local backups, git-ignored | local only |

Published showcase: https://roosewelt-nacth.github.io/HoopLife/ (GitHub Pages from `/docs`). Repo: https://github.com/Roosewelt-nacth/HoopLife. Nothing from `04_Reveal-3D` onward has been added to the showcase.

## 5. The 8-week coaching plan (user does the work)
Weekly loop (about 5 h): Study (1 h), Make (3 h), Review with Claude (1 h), Log. Weeks: 1 Taste and diagnosis (moodboard + brief) -> 2 Brand system (Figma guide + 3 Canva templates) -> 3 Photo language (Photopea) -> 4 Reel basics (CapCut 15 s) -> 5 Reel story (30 s recap) -> 6 Website design in Figma -> 7 Original mask character -> 8 Motion/3D and a commissioning decision. Details in `10_Learning/README.md`.

**Week 1 status:** moodboard v1 and v2 are done (v2 numbers the five favourites; no sentences yet). Claude reviewed both. The user chose: opening shot = their number 1, gritty and street, black/red/ash palette. Claude then built the draft homepage (`11_Draft`). **Open for the user:** the 5 "I like this because..." sentences, 3 sampled ash-grey hex codes, `brief-template.md`, `draft-critique.md`, and ONE redesigned section in Figma at 1440 wide (suggested: the hero), exported as PNG 1x into `10_Learning/week-01/` as `week-01_redesign_v1.png`. **Next action for Claude:** review those files, then start Week 2 (brand system). Do not do the redesign for them.

## 6. Known gaps and risks (be honest about these)
- The draft hero uses AI-painted art turned black and white. **No real photography or video exists yet** and that is the biggest gap. Ask the user for real photos/video of players and courts.
- The runs schedule in `11_Draft/home.html` (and the old site) is **sample data**, tagged "Sample". Real courts, days and times are needed (edit `SCHEDULE` at the top of the script).
- Hero copy says "Free, beginner-friendly" (from Lawrance's reel captions). Confirm it is still true.
- The hero art has a Spider-Man-style mask and a jersey trim that resembles an NBA team's colours. Check before merch or public launch.
- The wordmark (HOOPLIFE lettering) is still undecided. Round 8 options were rejected as "simple and not unique"; the Play Diagram concept was liked.
- The original launch date (24 Nov 2026) is very close. Ask the user whether it still applies and what must be ready by then.

## 7. How to run and build things locally (Windows 11)
- Preview server: `python -m http.server 8765` at the repo root (the old config is `.claude/launch.json`, which is git-ignored: `{"name":"hooplife-preview","runtimeExecutable":"python","runtimeArgs":["-m","http.server","8765"],"port":8765}`). Pages: `http://localhost:8765/11_Draft/home.html`.
- Pages that splice the funko figure code (`06_Site`, `07_Sheet`, `08_Hooper`, `04_Reveal-3D`, `05_World`) are built with `python <folder>/build.py`. Edit `src-*.html`, never the built file. `06_Site` also has one-off patch scripts that were already applied.
- `11_Draft/play.html` is generated: run `python 06_Site/build.py` then `python 11_Draft/make_play.py`.
- Rebuild the showcase: `powershell -ExecutionPolicy Bypass -File tools/build-site.ps1`.
- Screenshots that work reliably: headless Edge, e.g. `msedge --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader --window-size=1280,900 --virtual-time-budget=9000 --screenshot=out.png URL`. Add `?static=1` to `11_Draft/home.html` for full-page captures (forces reveal states).
- Browser pane tips: hash-only URL changes do not reload (add `?v=N`); the Instagram pane login does not persist across accounts.
- Python deps used: pillow, numpy, opencv-python-headless; Node 20 for `node --check`. ffmpeg came from `pip install imageio-ffmpeg` with a small `ffprobe` shim (in ignored `tools/skills/shim`; recreate if needed).
- PowerShell traps: variable names are case-insensitive (`$g` equals `$G`); `[IO.File]` needs absolute paths; `.Replace` has no count argument; avoid bash heredocs in PowerShell; bash `cd` can change the working directory.
- Do not run `git add -A` without checking sizes: the moodboard PNGs (88 MB and 131 MB) and `04_Reveal-3D/huashu/frames` are git-ignored on purpose (GitHub's 100 MB file limit). Small previews of the moodboards are in `10_Learning/week-01/previews/`.

## 8. How to continue from a new account
1. `git clone https://github.com/Roosewelt-nacth/HoopLife.git` (or pull) and open the folder in Claude Code. Read this file and `10_Learning/README.md`.
2. Set git identity to the same as existing commits (`git log -3 --format="%an %ae"`).
3. Start the preview server (section 7). Re-install the Python packages if a script fails.
4. Say to the user: where Week 1 stands (section 5) and ask for their work. Keep to coaching mode.
5. The user's large originals (moodboards, any Figma files) are on their own machine or in Figma, not in this repo.
6. Memory notes from the old account, in short: coaching mode; approve before building; quality bar (no flat 2D, say what is realistic); design taste (premium, original, B1 logo, no mascot in the logo).

## 9. Backlog (ask the user before starting any)
- Review the user's Week 1 deliverables; run Week 2 (brand system and templates).
- Get real photography/video and replace the hero art; get real schedule data.
- Decide the wordmark; decide if the game stays, and redesign it without the toy look.
- Update the GitHub Pages showcase (`tools/build-site.ps1`) with the new work after the user approves.
- Finish or drop the 3D logo reveal (`04_Reveal-3D`) and the paused intro v2.
- Secure the `@hooplife.community` handle and file the trademark (IP India, classes 41 and 25) via Lawrance.
