# Fahhemny video backup - repo manifest

Private backup of everything used to build the MCV Fahhemny AI course video.

## Contents by folder

### `(root)/` - 4 files
Full-video renders (fahhemny_full.mp4, v10, v11).
- `MANIFEST.md`
- `fahhemny_full.mp4`
- `fahhemny_full_v10.mp4`
- `fahhemny_full_v11.mp4`

### `prompts/` - 1 file
The real product-build prompts used with the AI coding agent.
- `prompts/MCV_Fahhemny_AI_Full_Website_Agent_Prompt.md`

### `docs/` - 11 files
Scripts, plans and style specs (course scripts v1-v4, scene plan, v12 plan).
- `docs/AGREEMENTS_AND_V12_PLAN.md`
- `docs/BODY_SCRIPT.md`
- `docs/COURSE_SCRIPT_v1.md`
- `docs/COURSE_SCRIPT_v2.md`
- `docs/COURSE_SCRIPT_v3.md`
- `docs/COURSE_SCRIPT_v4.md`
- `docs/README.md`
- `docs/SCENE_PLAN.md`
- `docs/STYLE_SPEC.md`
- `docs/USER_EDITED_SCRIPT_2026-12-06.md`
- `docs/section0v5.py`

### `audio/` - 39 files
Voiceover and audio assets.
- `audio/voiceover/`: 39 files

### `code/` - 24 files
Build scripts that generate the video sections.
- `code/preview_build/`: 1 files
- `code/section_builds/`: 22 files
- `code/tap_markers/`: 1 files

### `support/` - 63 files
Support files for sections 0-7 (see detail below).

From the builder's own pack manifest (sections 0-7 support files, no secrets):

- `support/scripts/` - build.py (shared helpers: text layers, fonts, glow, fade), build2.py, section0-7 build scripts (section*.py, _v2 variants), taprun.py (tap overlay for phone clips). Scripts identical to copies already in code/ were not duplicated.
- `support/sim/` - HTML simulations rendered frame by frame (chat, site1, site2, inspect, accounts, counter), lib.js, base.css, cur.svg (cursor), shot.js + package.json (node renderer). Identical copies of most sim files already live in code/section_builds/sim/.
- `support/recording/` - rec*.py, post*.py, probe.py, cam*.json, log*.json: browser recording + camera path scripts. Credentials are read from env vars EM and PW at run time; nothing stored.
- `support/audio_sfx/` - sfx1133.mp3 (Mixkit "Camera shutter hard click", the hook sound at 0.5 volume), other Mixkit SFX tried (1061, 1490, 2568 - identical copies already in project_files/audio/sfx_mixkit/), mk_*.html pages the SFX were fetched from (a Mixkit frontend accessToken in those pages was redacted).
- `support/fonts/` - f.ttf, f2.ttf (Arabic fonts used by build.py).
- `support/logos/` - real logos: Z.ai, GitHub, Vercel, Supabase (+ brand zip).
- `support/data/` - ids.txt + rank.py (Mixkit stock candidate search), pieces*.json / ev*.json (scene timings of earlier sections).
- `support/STOCK.md` - Mixkit stock IDs by section (URL pattern https://assets.mixkit.co/videos/ID/ID-720.mp4).

Not included per the builder: stock mp4 files (re-downloadable by ID), frame dumps, intermediate mp4/wav, phone recordings, WAV voice files.


### `video/` - 18 files
Rendered previews, per-section videos and tap samples.
- `video/previews/`: 1 files
- `video/sections/`: 15 files
- `video/tap_samples/`: 2 files

### `project_files/` - 216 files
Original production package: audio (narration takes, SFX, hook), code, fonts, recordings, stock clips.
- `project_files/README.md/`: 1 files
- `project_files/audio/`: 101 files
- `project_files/code/`: 38 files
- `project_files/data/`: 13 files
- `project_files/fonts/`: 4 files
- `project_files/recordings_slides_only/`: 18 files
- `project_files/stock/`: 33 files
- `project_files/video/`: 8 files
