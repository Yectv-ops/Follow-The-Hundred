"""Build the exact arguments for the Buffer MCP `create_post` call (CLAUDE.md section 7).
The agent passes the printed JSON to the tool AFTER the owner approves. This script never posts.

    python pipeline/buffer_post.py long  <slug> <asset_id> <YYYY-MM-DD>
    python pipeline/buffer_post.py short <slug> <asset_id> <YYYY-MM-DD>

Steps for the agent: (1) host the MP4 (host_media.py), (2) Buffer `upload_asset` with that URL -> asset id,
(3) this script -> args, (4) owner approves, (5) `create_post` with the args.
Checked against the live create_post schema on 2026-12-09: one `channelId` (no organizationId), media by asset id,
youtube.type is "regularVideo" (landscape / >3 min) or "short". Buffer has NO custom-thumbnail field for YouTube:
the 1280x720 thumbnail must be set by the owner in YouTube Studio (send it with the approval message).

Reads work/<slug>/meta.json: {"title": ..., "description": ..., "short_title": ..., "short_description": ...}
Times: long Sunday 10:00 ET, Shorts 18:00 ET. Offset from America/New_York (cross-check get_account currentTime).
"""
import json
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from common import WORK, load_json

ORG = "6b10adc856f21532041c22bb"  # for get_account / upload_asset
CHANNEL = "6b10bbeb8541f09ecb27293c"  # Follow The Hundred YouTube — the ONLY channel this repo may touch
DISCLAIMER = "Not financial advice. For education and entertainment."
AI_VOICE = False  # set True once the owner's cloned voice is used (CLAUDE.md section 2/6)


def due(date: str, hour: int) -> str:
    return datetime.fromisoformat(date).replace(hour=hour, tzinfo=ZoneInfo("America/New_York")).isoformat()


def main(kind: str, slug: str, asset_id: str, date: str) -> None:
    m = load_json(WORK / slug / "meta.json")
    title = m["title"] if kind == "long" else m["short_title"]
    desc = m["description"] if kind == "long" else m["short_description"]
    assert len(title) <= 100, f"title too long ({len(title)})"
    if not desc.rstrip().endswith(DISCLAIMER):
        desc = desc.rstrip() + "\n\n" + DISCLAIMER
    args = {
        "channelId": CHANNEL,
        "text": desc,
        "schedulingType": "automatic",
        "mode": "customScheduled",
        "dueAt": due(date, 10 if kind == "long" else 18),
        "assets": [{"video": {"id": asset_id, "metadata": {"title": title}}}],
        "metadata": {
            "youtube": {
                "type": "regularVideo" if kind == "long" else "short",
                "title": title,
                "categoryId": "27",
                "privacy": "public",
                "madeForKids": False,
                "notifySubscribers": True,
                "isAiGenerated": AI_VOICE,
            }
        },
    }
    print(json.dumps(args, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(*sys.argv[1:5])
