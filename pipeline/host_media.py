"""Host an MP4/PNG on the repo's `media` branch and print its public raw URL (CLAUDE.md section 7).

    python pipeline/host_media.py <file> <slug>            # upload, push, verify 200
    python pipeline/host_media.py --prune                   # delete published media older than 30 days

Uses a separate worktree so `main` is never touched. The branch is orphan (no code history).
Keeps the branch under 3 GB.
"""
import datetime as dt
import shutil
import subprocess
import sys
from pathlib import Path

from common import ROOT, load_json, run

REPO = "Yectv-ops/Follow-The-Hundred"
WT = ROOT.parent / ".fth-media"
LIMIT = 3 * 1024**3


def git(*a, cwd=WT, check=True):
    return subprocess.run(["git", *a], cwd=cwd, check=check, capture_output=True, text=True)


def worktree() -> None:
    if WT.exists():
        git("pull", "--rebase", "origin", "media", check=False)
        return
    have = git("ls-remote", "--heads", "origin", "media", cwd=ROOT).stdout.strip()
    if have:
        git("fetch", "origin", "media", cwd=ROOT)
        git("worktree", "add", str(WT), "FETCH_HEAD", cwd=ROOT)
        git("checkout", "-B", "media")
    else:
        git("worktree", "add", "--detach", str(WT), cwd=ROOT)
        git("checkout", "--orphan", "media")
        git("rm", "-rf", "--quiet", ".", check=False)
        (WT / "README.md").write_text("Media files for Follow The Hundred (served via raw URLs). Pruned after 30 days.\n")
        git("add", "README.md")
        git("commit", "-m", "media branch")


def size() -> int:
    return sum(p.stat().st_size for p in WT.rglob("*") if p.is_file() and ".git" not in p.parts)


def upload(src: Path, slug: str) -> str:
    worktree()
    dest = WT / dt.date.today().isoformat() / slug / src.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src.stat().st_size > 99 * 1024**2:
        sys.exit(f"{src.name} is over GitHub's 100 MB file limit: re-encode first (x264 -preset slow -tune animation -crf 20).")
    shutil.copy2(src, dest)
    if size() > LIMIT:
        sys.exit("media branch would exceed 3 GB — run --prune first.")
    rel = dest.relative_to(WT).as_posix()
    git("add", rel)
    git("commit", "-m", f"media: {rel}")
    for i in range(4):
        if git("push", "-u", "origin", "media", check=False).returncode == 0:
            break
        subprocess.run(["sleep", str(2 ** (i + 1))])
    else:
        sys.exit("push to media failed")
    url = f"https://raw.githubusercontent.com/{REPO}/media/{rel}"
    code = subprocess.run(["curl", "-sIL", "-o", "/dev/null", "-w", "%{http_code}", url], capture_output=True, text=True).stdout
    if code != "200":
        sys.exit(f"raw URL returned {code}: {url}")
    print(url)
    return url


def prune() -> None:
    """Delete date folders older than 30 days whose files are recorded as published in data/log.json."""
    worktree()
    log = load_json(ROOT / "data" / "log.json")
    published = {e.get("slug") for e in log if e.get("buffer_post_id")}
    cutoff = dt.date.today() - dt.timedelta(days=30)
    removed = []
    for d in WT.iterdir():
        try:
            day = dt.date.fromisoformat(d.name)
        except ValueError:
            continue
        if day < cutoff:
            for slug_dir in d.iterdir():
                if slug_dir.name in published:
                    run(["git", "rm", "-r", "--quiet", slug_dir.relative_to(WT)], cwd=WT)
                    removed.append(str(slug_dir.relative_to(WT)))
    if removed:
        git("commit", "-m", "media: prune " + ", ".join(removed))
        git("push", "origin", "media")
    print("pruned:", removed or "nothing")


if __name__ == "__main__":
    if sys.argv[1] == "--prune":
        prune()
    else:
        upload(Path(sys.argv[1]).resolve(), sys.argv[2])
