"""Append a video record to data/log.json (CLAUDE.md section 8). Pull --rebase before, commit+push after.

    python pipeline/log_video.py '{"date": "2026-12-13", "format": "long", "slug": "costco-hot-dog", ...}'

Fields: date, format (long|short|indie-short), slug, topic, look (scene types, 3D models, chart types,
chapter order), sources [urls], buffer_post_id, video_url.
"""
import json
import sys

from common import ROOT, load_json, save_json

REQUIRED = {"date", "format", "slug", "topic", "look", "sources"}

if __name__ == "__main__":
    rec = json.loads(sys.argv[1])
    missing = REQUIRED - rec.keys()
    if missing:
        sys.exit(f"missing fields: {sorted(missing)}")
    p = ROOT / "data" / "log.json"
    log = load_json(p)
    log.append(rec)
    save_json(p, log)
    print(f"logged {rec['slug']} ({rec['format']}); {len(log)} entries")
