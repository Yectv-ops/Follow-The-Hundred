# Production pipeline

Run order for one episode (`<slug>` = folder in `work/`). Keys come from env vars only (`ELEVEN_KEY`, `PIXABAY_KEY`).

| Step | Command / tool | Output |
|---|---|---|
| 0. Setup (fresh machine) | `pipeline/setup.sh` | node_modules, python deps |
| 1. Research | fill `work/<slug>/claims.md` from 10-K / official sources | claims with URL + page |
| 2. Split | fill `split.json`, run `python3 pipeline/split.py <slug>` | `episode.json` → `split.slices` |
| 3. Script | write `narration` per scene in `episode.json`, set `placeholder: false` | |
| 4. Fact check | independent agent checks script + on-screen text + description | APPROVED in claims.md |
| 5. Voice | `python3 pipeline/eleven.py narrate <slug>` (credit guard first) | `episode.built.json`, narration.mp3 |
| 6. Render | `pipeline/render.sh <slug> long` · `short` · `thumb` (plans sound effects with `sfx.py`, mixes to -14 LUFS) | `work/<slug>/out/*.mp4/png` (git-ignored) |
| 7. STT check | `python3 pipeline/stt_check.py work/<slug>/out/long.mp4 work/<slug>/episode.built.json` | WER ≤ 8 % |
| 8. Owner approval | send preview + title + description in Turkish | explicit OK |
| 9. Host | `python3 pipeline/host_media.py <file> <slug>` | public raw URL (200) |
| 10. Buffer | `upload_asset` (raw URL) → `python3 pipeline/buffer_post.py long <slug> <asset_id> <date>` → `create_post` | post id |
| 11. Log | `python3 pipeline/log_video.py '{...}'`, `git pull --rebase`, commit, push main | `data/log.json` |

Timing: scenes overlap by a 0.4 s transition; `pipeline/timeline.py` mirrors `EpisodeVideo.tsx` so narration, captions and effects stay in sync. Change both together.

Sound effects: `python3 pipeline/sfx.py make` synthesises `assets/sfx/*.wav` (whoosh, tick, pop, chime) — no downloads or licences.

Hero assets (once): `BPY_PYTHON=<python with bpy> pipeline/render_hero.sh` → `assets/hero/intro.mp4`, `sting.mp4`.

## Remotion

`remotion/` — one data-driven composition: an episode is a list of scenes in JSON (`remotion/src/types.ts`).
Look: studio lighting from a procedural environment map, soft shadows, ACES tone mapping, a camera that always moves,
kinetic (word-by-word) type and varied transitions (fade, slide, wipe, flip, push). 3D models are built in code
(`remotion/src/three/`); labels are canvas textures in the brand fonts.
Scene types: hero, sting, title, chapter, bar ($100 bar), number, bars, line, photo, three-bill, three-store,
three-hotdog, summary, teaser. Compositions: `LongVideo` 1920x1080, `Short` 1080x1920 (captions on), `Thumbnail` 1280x720.
`npx remotion studio` to preview. Fonts are vendored in `remotion/public/fonts` (OFL). On cloud machines the
pre-installed Chromium is used (see `remotion.config.ts`). New episode = new scene types / 3D models where possible,
so videos do not look the same (CLAUDE.md section 2).
