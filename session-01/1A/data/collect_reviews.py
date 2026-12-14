#!/usr/bin/env python3
"""Collect public reviews or YouTube comments for Project 1A.

Examples:
  pip install google-play-scraper youtube-comment-downloader

  # Collect Google Play reviews (default Glotelho app)
  python data/collect_reviews.py --source playstore --language both --count 100

  # Collect from another Play Store app
  python data/collect_reviews.py --source playstore --app-id com.example.app --language en

  # Collect YouTube comments from a video or channel video URL
  python data/collect_reviews.py --source youtube --url "https://www.youtube.com/watch?v=VIDEO_ID"

  # Choose your own output CSV
  python data/collect_reviews.py --source youtube --url "VIDEO_URL" --out data/my_comments.csv

The script appends new unique comments to the output file. Review language groups
manually before evaluation; automatic language detection is only a first guess.
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

FIELDS = [
    "id", "text", "language_group", "source_type", "source_url",
    "rating", "suggested_label", "label_annotator_1",
    "label_annotator_2", "error_category", "notes",
]

DEFAULT_APP_ID = "com.glotelho.ecommerce"


def clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", value or "").strip()


def guess_language_group(text: str, hint: str = "") -> str:
    """A simple first guess. Check the result manually."""
    low = f" {text.lower()} "
    pidgin_markers = (
        " abeg ", " wahala ", " dey ", " no be ", " wetin ", " wuna ",
        " una ", " sabi ", " pikin ", " trowey ", " ashia ", " na ",
        " don ", " go fit ", " how far ", " comot ", " tori ",
    )
    if any(marker in low for marker in pidgin_markers):
        return "pidgin_cs"
    if hint in ("fr", "en"):
        return hint
    french_markers = (" le ", " la ", " les ", " une ", " des ", " avec ", " pour ", " merci ", " très ", " livraison ")
    english_markers = (" the ", " this ", " that ", " with ", " delivery ", " very ", " good ", " app ")
    fr_hits = sum(word in low for word in french_markers)
    en_hits = sum(word in low for word in english_markers)
    return "fr" if fr_hits >= en_hits else "en"


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def write_rows(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for index, row in enumerate(rows, start=1):
            row["id"] = str(index)
            writer.writerow({field: row.get(field, "") for field in FIELDS})


def append_unique(existing: list[dict], incoming: list[dict]) -> int:
    seen = {clean_text(row.get("text", "")).casefold() for row in existing}
    added = 0
    for item in incoming:
        text = clean_text(item.get("text", ""))
        key = text.casefold()
        if not text or key in seen:
            continue
        seen.add(key)
        existing.append({
            "id": "",
            "text": text,
            "language_group": item.get("language_group", "other"),
            "source_type": item.get("source_type", ""),
            "source_url": item.get("source_url", ""),
            "rating": item.get("rating", ""),
            "suggested_label": "",
            "label_annotator_1": "",
            "label_annotator_2": "",
            "error_category": "",
            "notes": "Check language group and add sentiment labels.",
        })
        added += 1
    return added


def collect_playstore(app_id: str, language: str, country: str, count: int) -> list[dict]:
    try:
        from google_play_scraper import Sort, reviews
    except ImportError as error:
        raise SystemExit("Install the package with: pip install google-play-scraper") from error

    languages = ("fr", "en") if language == "both" else (language,)
    collected = []
    for lang in languages:
        print(f"Collecting up to {count} {lang} reviews from {app_id} ({country})...")
        batch, _ = reviews(
            app_id, lang=lang, country=country, sort=Sort.NEWEST, count=count
        )
        for item in batch:
            text = clean_text(item.get("content", ""))
            if len(text.split()) < 3 or len(text) > 1000:
                continue
            collected.append({
                "text": text,
                "language_group": guess_language_group(text, lang),
                "source_type": "google_play_review",
                "source_url": f"https://play.google.com/store/apps/details?id={app_id}",
                "rating": item.get("score", ""),
            })
    return collected


def collect_youtube(urls: list[str], limit: int, keep_all: bool) -> list[dict]:
    try:
        from youtube_comment_downloader import SORT_BY_POPULAR, YoutubeCommentDownloader
    except ImportError as error:
        raise SystemExit("Install the package with: pip install youtube-comment-downloader") from error

    downloader = YoutubeCommentDownloader()
    collected = []
    seen = set()
    for url in urls:
        print(f"Reading comments from {url}")
        try:
            stream = downloader.get_comments_from_url(url, sort_by=SORT_BY_POPULAR)
            for index, comment in enumerate(stream):
                if index >= limit:
                    break
                text = clean_text(str(comment.get("text", "")))
                key = text.casefold()
                if not text or key in seen or len(text.split()) < 3 or len(text) > 1000:
                    continue
                seen.add(key)
                group = guess_language_group(text)
                if not keep_all and group != "pidgin_cs":
                    continue
                collected.append({
                    "text": text,
                    "language_group": group,
                    "source_type": "youtube_comment",
                    "source_url": url,
                    "rating": "",
                })
        except Exception as error:
            print(f"Could not collect this URL: {error}")
    return collected


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect text for Project 1A.")
    parser.add_argument("--source", choices=["playstore", "youtube"], required=True)
    parser.add_argument("--out", type=Path, default=Path("data/project_1a_reviews.csv"))
    parser.add_argument("--app-id", default=DEFAULT_APP_ID)
    parser.add_argument("--language", choices=["fr", "en", "both"], default="both")
    parser.add_argument("--country", default="cm")
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--url", action="append", dest="urls", help="YouTube URL; repeat for multiple videos.")
    parser.add_argument("--limit-per-video", type=int, default=250)
    parser.add_argument("--keep-all", action="store_true", help="Keep all comments instead of only Pidgin/code-switching candidates.")
    args = parser.parse_args()

    if args.source == "playstore":
        new_rows = collect_playstore(args.app_id, args.language, args.country, args.count)
    else:
        if not args.urls:
            parser.error("For YouTube, provide at least one --url.")
        new_rows = collect_youtube(args.urls, args.limit_per_video, args.keep_all)

    existing = read_rows(args.out)
    added = append_unique(existing, new_rows)
    write_rows(args.out, existing)
    print(f"\nNew unique comments: {added}")
    print(f"Total comments in {args.out}: {len(existing)}")
    counts = {}
    for row in existing:
        group = row.get("language_group", "other")
        counts[group] = counts.get(group, 0) + 1
    for group, count in sorted(counts.items()):
        print(f"{group}: {count}")


if __name__ == "__main__":
    main()
