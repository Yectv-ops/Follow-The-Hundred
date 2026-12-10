# Follow The Hundred — channel rules

English-language faceless YouTube channel for a US audience (formerly "Verified Markets", same YouTube account, renamed in Dec 2026; old videos were set to private). The owner speaks Turkish: every message to him is in Turkish.

**Promise:** "Where every dollar actually goes." Each episode follows money spent at a famous company or industry (Costco, cinemas, airlines, gas stations…) and shows, with official numbers, who gets each slice.

## 1. Hard rules

- Publishing: on 2026-12-10 the owner chose "Evet, onaysız otomatik yayın": the weekly scheduled run (`pipeline/WEEKLY.md`) schedules each long video in Buffer WITHOUT per-episode approval, but only after the independent fact check says APPROVED and every check in WEEKLY.md passes; if any gate fails, nothing is published and the owner is notified. Anything outside that runbook still needs the owner's explicit approval.
- API keys are environment variables only. Never write a key into any file, commit, log or message. This repo is PUBLIC.
- Never use the ElevenLabs connector (that is another channel's account); use the REST API with `$ELEVEN_KEY`.
- Buffer: organization `6b10adc856f21532041c22bb`, channel `6b10bbeb8541f09ecb27293c` ONLY. Never touch another channel.
- Never use vidIQ upload/publish tools. Do not reply to or moderate YouTube comments.
- Never investment advice: every description ends with "Not financial advice. For education and entertainment."
- No persona: the channel never presents itself as an expert, analyst or named host. It is a channel that follows the money with sources.
- On any failure: Turkish SendUserMessage + PushNotification saying what happened and whether the owner must act. Never end silently.

## 2. YouTube policy (inauthentic content) — why videos must vary

Fewer, deeper, original videos. Each video adds analysis that does not exist elsewhere (our own split of $100 computed from filings). Look and structure must visibly differ from the previous videos in `data/log.json` (scene types, 3D models, chart types, chapter order). Never reuse a script structure word for word. Disclose synthetic voice (`isAiGenerated: true`) when the owner's cloned voice is used.

## 3. Facts without boredom

Sources: company 10-K / annual reports (SEC EDGAR), official industry bodies, government data. Every number goes in `work/<slug>/claims.md` with its source URL and page; derived numbers are recomputed in Python. An independent general-purpose agent that has not seen the research checks the final script + on-screen text + description (APPROVED / NOT APPROVED).

But the video is a STORY, not a report:
- Open with a puzzle the viewer already half-knows ("Why has the Costco hot dog cost $1.50 since 1985?"). Answer it only at the end; reveal pieces along the way.
- A twist or surprising fact every 60–90 seconds.
- Spoken numbers are rounded and made human ("about two dollars of every hundred — less than the coffee you bought this morning"). At most one number per sentence. The exact figure and source sit small in the lower corner of the screen, never read aloud.
- Short sentences, conversational, light humour allowed. No jargon without a one-line plain explanation.
- Every video ends with the signature "Where your $100 went" summary bar, then one line teasing the next episode.

## 4. Visual system

- 80–90 % code-made animation; real photos only 2–4 times per long video, where seeing the real thing matters (a real ship, a real store front). Real photos: Wikimedia Commons with a free licence, credit shown on screen and in the description; animate them (slow zoom, labels, numbers on top). No suitable photo → animate the scene instead; never block on it. Pixabay footage (`$PIXABAY_KEY`) is allowed sparingly, never with people's faces or brand logos.
- **Remotion** (React) is the main editor: compositions in `remotion/`. 3D scenes with **@remotion/three** (Three.js): low-poly stylised models (stores, planes, pumps, tickets, the $100 bill) built in code, rendered with software GL (`--gl=swangle`). Keep 3D throughout the video, not only the intro.
- **Blender** only for hero assets rendered once and reused (`assets/hero/`): the intro (a $100 bill flying in and slicing into five pieces, ~6 s) and the logo sting. Render them on the first run if missing (`pip install bpy` or the Blender binary; Cycles with low samples + denoise; if a render would take over ~60 min, make the intro in Three.js instead and say so). Commit the MP4s.
- Brand: cream `#F4EFE3` background, money green `#0E5C3A`, slice greens `#2F7550 #7FB08F #BFD9C6`, gold `#E2B84B` for profit, ink `#14261C`. Fonts: Space Grotesk (titles, text), JetBrains Mono (numbers, labels). The $100 bar split into slices is the signature visual.
- Visual change at least every 4–6 s. Subtle sound design (whoosh, tick when a number lands) about 20 dB under the voice; final mix -14 LUFS.

## 5. Formats

- **Long video (weekly):** 16:9, 1920x1080, 10–14 min. Hook (≤20 s) → 4–6 chapters → "Where your $100 went" → teaser. Thumbnail 1280x720 in code: one object + one number + ≤4 words. Chapters with the yt-chapters skill if available.
- **Two Shorts cut from it:** 1080x1920, 30–50 s, re-edited for vertical (not a crop), own hook, captions, frame 0 = thumbnail, last line "Full breakdown on the channel."
- **One independent Short (weekly):** a single surprising split ("How much of your $15 movie ticket goes to the studio?"), not covered by the week's long video.

## 6. Voice

- Owner's cloned voice: NOT YET CREATED. When it exists, its voice_id goes here and is used for all narration.
- Until then: ElevenLabs "Brad". Credit guard: GET `https://api.elevenlabs.io/v1/user/subscription`; keep at least 20,000 characters remaining after the run (the account is shared with Worth It Job). If not enough, alert the owner before generating.
- Check every final video with speech-to-text against the script.

## 7. Hosting and publishing

- Host MP4s on this repo's `media` branch (public raw URL, must return 200 via `curl -sIL`). Keep the branch under 3 GB; delete media older than 30 days that is already published.
- Buffer `create_post`: schedulingType "automatic", mode "customScheduled", correct America/New_York offset (get_account currentTime is the reference). metadata.youtube: type "regularVideo" (long) or "short", title ≤100 chars, categoryId "27", privacy "public", madeForKids false, notifySubscribers true, isAiGenerated per section 6. Media goes in by asset id (`upload_asset` with the raw URL first). Buffer cannot set a custom YouTube thumbnail: send the thumbnail to the owner to set in YouTube Studio.
- Schedule: long video Sunday 10:00 ET; cut Shorts Monday and Wednesday 18:00 ET; independent Short Friday 18:00 ET.
- If Buffer cannot post a long video, send the owner the MP4, thumbnail, title, description and chapters for manual upload.

## 8. Records

- `data/topics.md`: topic backlog. `data/log.json`: every video (date, format, topic, look notes, sources, Buffer post id). Always `git pull --rebase` before committing; commit and push `main`.
- Reusable code lives in `pipeline/` and `remotion/`. The old Verified Markets repo (`Yectv-ops/verified-markets`) has a working Shorts pipeline (setup.sh, publish.py, stt_check.py) — copy and adapt what helps, never its finance-news format.
