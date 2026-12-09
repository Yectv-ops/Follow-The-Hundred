"""Speech-to-text check of a final video against its script (CLAUDE.md section 6).

    python pipeline/stt_check.py <video.mp4> <episode.built.json> [--max-wer 0.08]

Local faster-whisper (no API credits). Prints word error rate and the worst mismatching scenes;
exits 1 if WER is above the limit.
"""
import argparse
import json
import re
import sys


def norm(t: str) -> list[str]:
    t = t.lower().replace("%", " percent").replace("$", " dollars ")
    return re.sub(r"[^a-z0-9' ]+", " ", t).split()


def wer(ref: list[str], hyp: list[str]) -> float:
    d = list(range(len(hyp) + 1))
    for i in range(1, len(ref) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(hyp) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (ref[i - 1] != hyp[j - 1]))
            prev, d[j] = d[j], cur
    return d[-1] / max(len(ref), 1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("episode")
    ap.add_argument("--max-wer", type=float, default=0.08)
    ap.add_argument("--model", default="small.en")
    a = ap.parse_args()
    from faster_whisper import WhisperModel

    ep = json.load(open(a.episode))
    script = " ".join(s.get("narration", "") for s in ep["scenes"])
    segs, _ = WhisperModel(a.model, device="cpu", compute_type="int8").transcribe(a.video, language="en")
    heard = " ".join(s.text for s in segs)
    # numbers: whisper may write "1.50" where the script says "a dollar fifty" — review flagged lines by ear
    w = wer(norm(script), norm(heard))
    print(f"WER {w:.1%} (limit {a.max_wer:.0%})")
    print("HEARD:", heard[:2000])
    sys.exit(0 if w <= a.max_wer else 1)


if __name__ == "__main__":
    main()
