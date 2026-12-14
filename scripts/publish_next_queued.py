#!/usr/bin/env python3
"""Publish due LinkedIn posts from linkedin-queue/<slug>/ and archive them to linkedin-queue/posted/."""

import datetime as dt
import os
import shutil
import sys
from pathlib import Path

from linkedin_post import create_post

REPO_ROOT = Path(__file__).resolve().parent.parent
QUEUE_DIR = REPO_ROOT / "linkedin-queue"
POSTED_DIR = QUEUE_DIR / "posted"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def is_due(folder: Path, now_ist: dt.datetime, force_slug: str | None = None) -> bool:
    if force_slug and folder.name == force_slug:
        return True
    schedule_file = folder / "schedule.txt"
    if not schedule_file.exists():
        # Unscheduled folders wait until explicitly given a schedule.txt or forced manually
        return False
    raw = schedule_file.read_text(encoding="utf-8").strip()
    if not raw:
        return False
    # Accept YYYY-MM-DD or YYYY-MM-DD HH:MM (interpreted in IST)
    fmt = "%Y-%m-%d %H:%M" if " " in raw else "%Y-%m-%d"
    target = dt.datetime.strptime(raw, fmt).replace(tzinfo=IST)
    return now_ist >= target


def main() -> int:
    if not QUEUE_DIR.exists():
        print("No linkedin-queue/ directory found.")
        return 0

    POSTED_DIR.mkdir(parents=True, exist_ok=True)
    force_slug = os.environ.get("FORCE_SLUG", "").strip() or None
    now_ist = dt.datetime.now(IST)
    published_any = False

    for folder in sorted(QUEUE_DIR.iterdir()):
        if not folder.is_dir() or folder.name == "posted":
            continue
        post_file = folder / "post.txt"
        if not post_file.exists():
            continue
        if not is_due(folder, now_ist, force_slug):
            print(f"Skipping {folder.name} (not due yet or awaiting schedule.txt)")
            continue

        text = post_file.read_text(encoding="utf-8").strip()
        image_path = None
        for candidate in ("image.jpg", "image.jpeg", "image.png"):
            p = folder / candidate
            if p.exists():
                image_path = str(p)
                break

        status, post_urn = create_post(text=text, image_path=image_path)
        print(f"Published {folder.name}: HTTP {status} | {post_urn}")
        shutil.move(str(folder), str(POSTED_DIR / folder.name))
        published_any = True

    if not published_any:
        print("No due posts in linkedin-queue/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
