#!/usr/bin/env python3
"""Collect public YouTube comments for MCF683 Project 2A.

This collector only reads publicly accessible comments. It does not download
video files or bypass sign-in, disabled comments, CAPTCHAs or access controls.
Language labels are suggestions and require human review.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from typing import Iterator

from language_detector import analyse_language_mix

FIELDS = ["comment_id", "text", "language_mix", "source_basis"]
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
PHONE_RE = re.compile(r"(?<!\w)\+?\d[\d\s().-]{6,}\d(?!\w)")
URL_RE = re.compile(r"https?://\S+|www\.\S+", re.I)
HANDLE_RE = re.compile(r"(?<!\w)@[A-Za-z0-9_.-]{2,}")
LOCATION_INTRO_RE = re.compile(
    r"\b(?:watching|listening|joining|writing|checking in)\s+from\s+[^.!?;]+",
    re.I,
)
NAME_INTRO_RE = re.compile(r"\bmy name is\s+[^,.!?;]+", re.I)


def redact_obvious_identifiers(text: str) -> str:
    """Remove common direct identifiers; this is not complete anonymisation."""
    text = EMAIL_RE.sub(" <EMAIL> ", text)
    text = PHONE_RE.sub(" <PHONE> ", text)
    text = URL_RE.sub(" <URL> ", text)
    text = HANDLE_RE.sub(" <HANDLE> ", text)
    text = LOCATION_INTRO_RE.sub(" <LOCATION> ", text)
    text = NAME_INTRO_RE.sub(" <NAME> ", text)
    return re.sub(r"\s+", " ", text).strip()


def normalise_duplicate_key(text: str) -> str:
    text = text.casefold()
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def make_comment_id(raw_id: str, video_url: str, text: str) -> str:
    source = raw_id or f"{video_url}|{text}"
    return hashlib.sha256(source.encode("utf-8")).hexdigest()[:20]


def load_sources(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    sources = data.get("sources", [])
    if not isinstance(sources, list) or not sources:
        raise ValueError("The source configuration must contain a non-empty 'sources' list.")
    for index, source in enumerate(sources, start=1):
        if not source.get("name") or not source.get("url"):
            raise ValueError(f"Source {index} must have both 'name' and 'url'.")
        if source.get("type") not in {"playlist", "channel", "video"}:
            raise ValueError(f"Source {index} has an unsupported type: {source.get('type')}")
    return sources


def flatten_entries(info: dict) -> Iterator[dict]:
    for entry in info.get("entries") or []:
        if not entry:
            continue
        if entry.get("entries"):
            yield from flatten_entries(entry)
        else:
            yield entry


def entry_video_url(entry: dict) -> str | None:
    url = entry.get("webpage_url") or entry.get("url")
    if isinstance(url, str) and url.startswith("http"):
        if "watch?v=" in url or "youtu.be/" in url or "/shorts/" in url:
            return url
    video_id = entry.get("id")
    if video_id and len(str(video_id)) == 11:
        return f"https://www.youtube.com/watch?v={video_id}"
    return None


def list_source_videos(source: dict, max_videos: int) -> list[dict]:
    if source["type"] == "video":
        return [{"url": source["url"], "title": source.get("title", source["name"])}]

    try:
        from yt_dlp import YoutubeDL
    except ImportError as exc:
        raise RuntimeError("Install yt-dlp with: python -m pip install -r requirements-collector.txt") from exc

    options = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": "in_playlist",
        "ignoreerrors": True,
        "playlistend": max_videos,
    }
    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(source["url"], download=False)

    if not info:
        return []
    entries = list(flatten_entries(info))
    videos = []
    seen = set()
    for entry in entries:
        video_url = entry_video_url(entry)
        if not video_url or video_url in seen:
            continue
        seen.add(video_url)
        videos.append({"url": video_url, "title": entry.get("title") or "Untitled video"})
        if len(videos) >= max_videos:
            break
    return videos


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_rows(path: Path, rows: list[dict], append: bool = True) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if append and path.exists() else "w"
    needs_header = mode == "w" or path.stat().st_size == 0
    with path.open(mode, encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
        if needs_header:
            writer.writeheader()
        writer.writerows(rows)


def make_output_row(comment: dict, source: dict, video: dict) -> dict | None:
    raw_text = str(comment.get("text") or "").strip()
    if not raw_text:
        return None
    # Remove common direct identifiers before writing the text to CSV.
    text = redact_obvious_identifiers(raw_text)
    if len(text.split()) < 2:
        return None
    label = analyse_language_mix(text)["label"]
    comment_id = make_comment_id(
        str(comment.get("cid") or ""),
        video["url"],
        text,
    )
    basis = (
        f"YouTube | {source['name']} | {video.get('title', 'Untitled video')} "
        f"| {video['url']}"
    )
    return {
        "comment_id": comment_id,
        "text": text,
        "language_mix": label,
        "source_basis": basis,
    }


def write_language_review(input_path: Path, output_path: Path) -> None:
    rows = read_rows(input_path)
    review_fields = [
        "comment_id", "text", "old_language_mix", "suggested_language_mix",
        "confidence", "reason", "source_basis",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    counts = {}
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=review_fields)
        writer.writeheader()
        for row in rows:
            result = analyse_language_mix(row.get("text", ""))
            counts[result["label"]] = counts.get(result["label"], 0) + 1
            writer.writerow({
                "comment_id": row.get("comment_id", ""),
                "text": row.get("text", ""),
                "old_language_mix": row.get("language_mix", ""),
                "suggested_language_mix": result["label"],
                "confidence": result["confidence"],
                "reason": result["reason"],
                "source_basis": row.get("source_basis", ""),
            })
    print(f"Reviewed {len(rows)} rows. Suggested labels: {counts}")
    print(f"Review file saved locally to: {output_path}")
    print("Manually check the review file before replacing any labels.")


def collect(args: argparse.Namespace) -> None:
    try:
        from youtube_comment_downloader import (
            SORT_BY_POPULAR, SORT_BY_RECENT, YoutubeCommentDownloader,
        )
    except ImportError as exc:
        raise RuntimeError(
            "Install youtube-comment-downloader with: "
            "python -m pip install -r requirements-collector.txt"
        ) from exc

    config_path = Path(args.source_config)
    output_path = Path(args.out)
    sources = load_sources(config_path)
    existing_rows = [] if args.replace else read_rows(output_path)
    seen_ids = {row.get("comment_id", "") for row in existing_rows}
    seen_text = {
        normalise_duplicate_key(row.get("text", ""))
        for row in existing_rows
    } if args.dedupe_text else set()

    if args.replace:
        write_rows(output_path, [], append=False)

    downloader = YoutubeCommentDownloader()
    sort_by = SORT_BY_RECENT if args.sort == "recent" else SORT_BY_POPULAR
    total_added = 0

    for source in sources:
        print(f"\nSource: {source['name']}")
        try:
            videos = list_source_videos(source, args.max_videos_per_source)
        except Exception as exc:
            print(f"  Could not list videos: {exc}")
            continue

        if not videos:
            print("  No videos found or source unavailable.")
            continue

        source_added = 0
        for video_index, video in enumerate(videos, start=1):
            added_for_video = []
            try:
                comments = downloader.get_comments_from_url(video["url"], sort_by=sort_by)
                for comment_index, comment in enumerate(comments, start=1):
                    row = make_output_row(comment, source, video)
                    if not row:
                        continue
                    if row["comment_id"] in seen_ids:
                        continue
                    text_key = normalise_duplicate_key(row["text"])
                    if args.dedupe_text and text_key in seen_text:
                        continue

                    seen_ids.add(row["comment_id"])
                    seen_text.add(text_key)
                    added_for_video.append(row)
                    if comment_index >= args.limit_per_video:
                        break

                if added_for_video:
                    write_rows(output_path, added_for_video, append=True)
                    source_added += len(added_for_video)
                    total_added += len(added_for_video)
                print(
                    f"  [{video_index}/{len(videos)}] "
                    f"{video.get('title', 'Untitled')}: +{len(added_for_video)}"
                )
            except Exception as exc:
                print(f"  Video skipped ({video['url']}): {exc}")
            time.sleep(args.delay)

        print(f"  Added from source: {source_added}")

    print(f"\nCollection finished. New comments added: {total_added}")
    print(f"CSV: {output_path.resolve()}")
    print("Review language suggestions and possible identifiers manually before analysis or sharing.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Collect and review Project 2A YouTube comments.")
    parser.add_argument("--source-config", default="sources.json")
    parser.add_argument("--out", default="project_2a_comments.csv")
    parser.add_argument("--max-videos-per-source", type=int, default=40)
    parser.add_argument("--limit-per-video", type=int, default=300)
    parser.add_argument("--sort", choices=("recent", "popular"), default="recent")
    parser.add_argument("--delay", type=float, default=1.0)
    parser.add_argument("--dedupe-text", action="store_true")
    parser.add_argument("--replace", action="store_true")
    parser.add_argument("--relabel-existing", action="store_true")
    parser.add_argument("--review-out", default="project_2a_language_review.csv")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.relabel_existing:
        write_language_review(Path(args.out), Path(args.review_out))
        return
    if args.max_videos_per_source < 1 or args.limit_per_video < 1:
        raise SystemExit("Video and comment limits must both be positive.")
    if args.delay < 0:
        raise SystemExit("Delay cannot be negative.")
    collect(args)


if __name__ == "__main__":
    main()
