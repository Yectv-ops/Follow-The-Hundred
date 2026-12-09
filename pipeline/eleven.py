"""ElevenLabs REST (never the connector — CLAUDE.md section 1).

    python pipeline/eleven.py credits <slug>        # credit guard only
    python pipeline/eleven.py narrate <slug>        # guard + per-scene TTS + timings + captions

Reads work/<slug>/episode.json, writes:
  remotion/public/episodes/<slug>/narration.mp3
  work/<slug>/episode.built.json   (scene seconds fitted to the voice, captions for Shorts)
"""
import base64
import sys
import tempfile
from pathlib import Path

import requests

from common import PUBLIC, WORK, duration, env, load_json, run, save_json

API = "https://api.elevenlabs.io/v1"
VOICE_NAME = "Brad"  # until the owner's cloned voice exists (CLAUDE.md section 6)
VOICE_ID = None  # set to the owner's cloned voice_id when it exists
MODEL = "eleven_multilingual_v2"  # GUESS: stable default; try eleven_v3 once the script is final
RESERVE = 20_000  # characters that must remain after the run (shared with Worth It Job)
PAD = 0.35  # seconds of air after each scene's narration
MIN_SCENE = 2.0


def h():
    return {"xi-api-key": env("ELEVEN_KEY")}


def remaining() -> int:
    r = requests.get(f"{API}/user/subscription", headers=h(), timeout=30)
    r.raise_for_status()
    s = r.json()
    return int(s["character_limit"]) - int(s["character_count"])


def guard(chars: int) -> None:
    left = remaining()
    print(f"ElevenLabs: {left:,} chars left, this run needs {chars:,}, reserve {RESERVE:,}")
    if left - chars < RESERVE:
        sys.exit("NOT ENOUGH CREDITS — alert the owner before generating.")


def voice_id() -> str:
    if VOICE_ID:
        return VOICE_ID
    r = requests.get(f"{API}/voices", headers=h(), timeout=30)
    r.raise_for_status()
    for v in r.json()["voices"]:
        if v["name"].split(" ")[0].lower() == VOICE_NAME.lower():
            return v["voice_id"]
    sys.exit(f"Voice '{VOICE_NAME}' not found in this ElevenLabs account (add it from the Voice Library).")


def tts(text: str, vid: str, out: Path) -> dict:
    r = requests.post(
        f"{API}/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
        headers=h(),
        json={"text": text, "model_id": MODEL, "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.15}},
        timeout=300,
    )
    r.raise_for_status()
    j = r.json()
    out.write_bytes(base64.b64decode(j["audio_base64"]))
    return j["alignment"]


def words_from_alignment(al: dict, offset: float):
    words, cur, start = [], "", None
    for ch, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if cur:
                words.append((start + offset, last + offset, cur))
            cur, start = "", None
        else:
            if start is None:
                start = s
            cur += ch
            last = e
    if cur:
        words.append((start + offset, last + offset, cur))
    return words


def captions(words, max_words=4):
    out, chunk = [], []
    for w in words:
        chunk.append(w)
        if len(chunk) == max_words or w[2][-1] in ".?!,":
            out.append({"start": round(chunk[0][0], 2), "end": round(chunk[-1][1] + 0.1, 2), "text": " ".join(x[2] for x in chunk)})
            chunk = []
    if chunk:
        out.append({"start": round(chunk[0][0], 2), "end": round(chunk[-1][1] + 0.1, 2), "text": " ".join(x[2] for x in chunk)})
    return out


def narrate(slug: str) -> None:
    ep = load_json(WORK / slug / "episode.json")
    if ep.get("placeholder"):
        sys.exit("episode.json is still marked placeholder=true — finish claims.md and the script first.")
    chars = sum(len(s.get("narration", "")) for s in ep["scenes"])
    guard(chars)
    vid = voice_id()
    outdir = PUBLIC / "episodes" / slug
    outdir.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    parts, t, words = [], 0.0, []
    for i, s in enumerate(ep["scenes"]):
        text = s.get("narration", "").strip()
        p = tmp / f"{i:03d}.mp3"
        if text:
            al = tts(text, vid, p)
            words += words_from_alignment(al, t)
            s["seconds"] = round(max(duration(p) + PAD, MIN_SCENE), 2)
            run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-af", f"apad=whole_dur={s['seconds']}", "-ar", "44100", tmp / f"{i:03d}.wav"])
        else:
            run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", s["seconds"], tmp / f"{i:03d}.wav"])
        parts.append(tmp / f"{i:03d}.wav")
        t += s["seconds"]
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:a", "libmp3lame", "-b:a", "192k", outdir / "narration.mp3"])
    ep["audio"] = f"episodes/{slug}/narration.mp3"
    ep["captions"] = captions(words)
    save_json(WORK / slug / "episode.built.json", ep)
    print(f"narration: {t:.1f}s, {len(ep['captions'])} caption chunks")


if __name__ == "__main__":
    cmd, slug = sys.argv[1], sys.argv[2]
    if cmd == "credits":
        ep = load_json(WORK / slug / "episode.json")
        guard(sum(len(s.get("narration", "")) for s in ep["scenes"]))
    elif cmd == "narrate":
        narrate(slug)
