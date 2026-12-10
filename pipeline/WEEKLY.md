# Weekly run: one long video + two Shorts cut from it, end to end

A scheduled task runs this every Thursday. Goal: next Sunday's long video is produced, checked and scheduled in
Buffer for Sunday 10:00 America/New_York, plus two vertical Shorts cut from it for Monday and Wednesday 18:00 ET.
Keep each run lean (the owner is on a Claude Pro plan): no extra renders or check rounds beyond what a gate needs. The owner authorised publishing without per-episode approval on
2026-12-10 (CLAUDE.md §1), but only when every gate below passes. Follow CLAUDE.md in full; this file sets the
order of work. Messages to the owner are in Turkish, short, and lead with the outcome.

## 0. Setup (fresh container)
- Run `pipeline/setup.sh`.
- The narration key comes from `$ELEVEN_KEY` or `$ELEVENLABS_API_KEY` in the cloud environment's variables. If
  neither is set: STOP. Tell the owner in Turkish that the key must be added under environment variables
  (claude.ai/code → Default environment → gear), and end the run.
- The container is reclaimed when the session goes idle. Run every long step (render, re-encode) inside the turn,
  in the foreground or as a background task polled with `sleep 540` in foreground calls. Never end the turn while
  a render is running.

## 1. Topic
- Take the first unmarked topic in `data/topics.md`.
- If a topic's key facts can't be sourced from filings or official bodies, mark it `[skipped YYYY-MM-DD: reason]`
  and go to the next one.
- Compare against `data/log.json`. Scene types, 3D models, chart types and chapter order must visibly differ from
  past videos.

## 2. Research → `work/<slug>/`
- Write these files:
  - `claims.md`: every number with its source URL and item/page.
  - `split.json`, then run `pipeline/split.py`.
  - `build_episode.py`, which generates `episode.json`. Use `work/costco-hot-dog/` as the example.
  - `meta.json`:
    - title ≤100 characters;
    - description with chapters, sources and the AI-voice note;
    - last line "Not financial advice. For education and entertainment."
- SEC access: curl to sec.gov is blocked, so use WebFetch on sec.gov Archives URLs. FilingSummary.xml lists the
  XBRL R pages.
- Length: real narration runs about 0.4 s per word, and build_episode's estimate comes out ~20% long. Aim for
  1,550–1,800 words, which gives a 10–12 min video.
- Story rules (CLAUDE.md §3):
  - puzzle hook;
  - a twist every 60–90 s;
  - at most one number per spoken sentence;
  - summary bar, then the teaser.
- Visuals: add at least one NEW visual per episode, either a new 3D model in `remotion/src/three/` or a new scene
  type. Render stills of the new scenes (`npx remotion still LongVideo ... --frame=N`) and look at them before
  narrating.

## 3. Independent check (gate)
- Spawn a fresh general-purpose agent that has not seen the research. It must not open claims.md.
- It checks narration, on-screen text, source tags and the description against primary sources, and replies
  APPROVED or NOT APPROVED with fixes.
- Apply the fixes, then re-check with a NEW agent. Repeat until APPROVED, at most 5 rounds.
- If it is still not approved after 5 rounds: do NOT publish, and notify the owner.
- Record every round in claims.md.

## 4. Narration
- Run `python3 pipeline/eleven.py credits <slug>`. It keeps a reserve of ≥20,000 characters for the shared
  account. If there are not enough credits: notify the owner and stop.
- Run `python3 pipeline/eleven.py narrate <slug>`. It writes `episode.built.json` and `narration.mp3`.
- Gate: the narration must be at least 10 min. If it is short, add verified content and re-check (step 3).

## 5. Render, mix, checks
1. Props: `python3 -c "import json; print(json.dumps({'ep': json.load(open('work/<slug>/episode.built.json'))}))" > /tmp/props.json`
2. Render, muted (about 22 min for 10 min of video on 4 cores). From `remotion/`:
   `npx remotion render LongVideo ../work/<slug>/out/raw_long.mp4 --props=/tmp/props.json --gl=swangle --muted`
3. Sound effects plan: `python3 pipeline/sfx.py plan <slug>`
4. Mix:
   `python3 pipeline/mix.py work/<slug>/out/raw_long.mp4 remotion/public/<episode audio> work/<slug>/out/long.mp4 --sfx work/<slug>/sfx.json`
5. Re-encode under GitHub's 100 MB file limit. If the result is still over 95 MB, raise crf.
   `ffmpeg -i long.mp4 -c:v libx264 -preset slow -tune animation -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart long_web.mp4`
6. Thumbnail: `pipeline/render.sh <slug> thumb` writes thumbnail.png.
7. Gate, speech: `python3 pipeline/stt_check.py <video> work/<slug>/episode.built.json --engine eleven`. WER must
   be ≤ 8%.
8. Gate, visuals: build a contact sheet of frames (`ffmpeg ... -vf "fps=1/26,scale=384:216,tile=6x4"`) and look
   for broken or empty scenes.

## 5b. Two Shorts cut from the long video
- Example: `work/costco-hot-dog/build_shorts.py`. It writes `work/<slug>-short1/` and `-short2/`, each with an
  `episode.json` (and the parent's `split`) and a `meta.json` (title ≤100 incl. "#shorts", short description ending
  with the disclaimer, `short_title` / `short_description` = the same).
- Each Short:
  - 30–50 s, which is about 85–100 words;
  - its own hook;
  - re-edited for vertical, not a crop;
  - one idea from the long video;
  - built only from facts already in claims.md;
  - last spoken line "Full breakdown on the channel."
- First scene `"instant": true`, so frame 0 is a finished cover (the Short's thumbnail).
- The two Shorts must differ from each other in scene types. Captions are automatic in the vertical format.
- Run the independent check on both Shorts with one fresh agent (same rules, same gate).
- Narrate each: `python3 pipeline/eleven.py narrate <slug>-shortN`.
- Render each: `npx remotion render Short ../work/<slug>-shortN/out/raw_short.mp4 --props=<built props> --gl=swangle --muted`
  (about 1 min each).
- Then for each: `sfx.py plan`, then `mix.py` into `short.mp4`, then `stt_check.py --engine eleven` (WER ≤ 8 %).
- Contact sheet: look for clipped labels.
- Publish: `host_media.py`, `upload_asset`, `buffer_post.py short <slug>-shortN <asset_id> <Monday / Wednesday after the
  long video>`, `create_post`, then `log_video.py`.
- If a Short fails a gate, skip that Short (the long video still goes out) and say so in the report.

## 6. Publish (only when every gate above passed)
- Copy `long_web.mp4` to a file named `long.mp4`, then run `python3 pipeline/host_media.py <that file> <slug>`. It
  prints the raw URL and checks that it returns 200.
- Buffer:
  - org `6b10adc856f21532041c22bb`;
  - channel `6b10bbeb8541f09ecb27293c` ONLY (Buffer still shows it as "Verified Markets").
- Buffer steps:
  1. `upload_asset` with the raw URL, which returns the asset id.
  2. `python3 pipeline/buffer_post.py long <slug> <asset_id> <next Sunday YYYY-MM-DD>` prints the create_post args.
  3. `create_post` with those args.
  4. Check that dueAt is in the future against get_account currentTime.
- Records:
  - run `python3 pipeline/log_video.py '{...}'` with the Buffer post id;
  - mark the topic in data/topics.md;
  - commit on the session's branch, push, and open a PR to main.

## 7. Report (Turkish, ≤80 words)
- Include:
  - the titles (long video + both Shorts);
  - the Sunday / Monday / Wednesday times in Turkey (18:00 in winter, 17:00 in summer);
  - the PR link;
  - the thumbnail, copied to `/mnt/project-files/<slug>/` when available.
- Buffer cannot set YouTube thumbnails, so the owner sets it in YouTube Studio after the video goes live.
- On any failure: say what failed, that nothing was published, and whether the owner must act. Never end silently.
