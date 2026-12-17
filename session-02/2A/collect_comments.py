#!/usr/bin/env python3
"""Collect public YouTube comments for MCF683 Project 2A."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, time
from pathlib import Path
from typing import Iterator
from language_detector import analyse_language_mix

FIELDS = ["comment_id", "text", "language_mix", "source_basis"]

def load_sources(path: Path) -> list[dict]:
    sources = json.loads(path.read_text(encoding="utf-8")).get("sources", [])
    if not sources:
        raise ValueError("sources.json must contain a non-empty 'sources' list.")
    for source in sources:
        if not source.get("name") or not source.get("url"):
            raise ValueError("Every source needs a name and URL.")
        if source.get("type") not in {"playlist", "channel", "video"}:
            raise ValueError(f"Unsupported source type: {source.get('type')}")
    return sources

def flatten_entries(info: dict) -> Iterator[dict]:
    for entry in info.get("entries") or []:
        if not entry: continue
        if entry.get("entries"): yield from flatten_entries(entry)
        else: yield entry

def video_url(entry: dict) -> str | None:
    url = entry.get("webpage_url") or entry.get("url")
    if isinstance(url, str) and url.startswith("http") and any(x in url for x in ("watch?v=", "youtu.be/", "/shorts/")):
        return url
    video_id = entry.get("id")
    return f"https://www.youtube.com/watch?v={video_id}" if video_id and len(str(video_id)) == 11 else None

def list_videos(source: dict, limit: int) -> list[dict]:
    if source["type"] == "video":
        return [{"url": source["url"], "title": source.get("title", source["name"])}]
    from yt_dlp import YoutubeDL
    options = {"quiet": True, "no_warnings": True, "skip_download": True,
               "extract_flat": "in_playlist", "ignoreerrors": True, "playlistend": limit}
    with YoutubeDL(options) as ydl: info = ydl.extract_info(source["url"], download=False)
    videos, seen = [], set()
    for entry in flatten_entries(info or {}):
        url = video_url(entry)
        if url and url not in seen:
            seen.add(url); videos.append({"url": url, "title": entry.get("title") or "Untitled video"})
        if len(videos) >= limit: break
    return videos

def read_rows(path: Path) -> list[dict]:
    if not path.exists(): return []
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

def write_rows(path: Path, rows: list[dict], append: bool = True) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if append and path.exists() else "w"
    header = mode == "w" or path.stat().st_size == 0
    with path.open(mode, encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if header: writer.writeheader()
        writer.writerows(rows)

def duplicate_key(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", text.casefold())).strip()

def make_row(comment: dict, source: dict, video: dict) -> dict | None:
    # Keep the public comment text unchanged; cleaning happens in the notebook.
    text = str(comment.get("text") or "").strip()
    if len(text.split()) < 2: return None
    raw_id = str(comment.get("cid") or f"{video['url']}|{text}")
    comment_id = hashlib.sha256(raw_id.encode("utf-8")).hexdigest()[:20]
    label = analyse_language_mix(text)["label"]
    basis = f"YouTube | {source['name']} | {video['title']} | {video['url']}"
    return {"comment_id": comment_id, "text": text, "language_mix": label, "source_basis": basis}

def collect(args: argparse.Namespace) -> None:
    from youtube_comment_downloader import SORT_BY_POPULAR, SORT_BY_RECENT, YoutubeCommentDownloader
    output = Path("project_2a_comments.csv")
    sources = load_sources(Path("sources.json"))
    existing = [] if args.fresh else read_rows(output)
    seen_ids = {row.get("comment_id", "") for row in existing}
    seen_text = {duplicate_key(row.get("text", "")) for row in existing}
    if args.fresh: write_rows(output, [], append=False)
    downloader = YoutubeCommentDownloader()
    sort_order = SORT_BY_RECENT if args.recent else SORT_BY_POPULAR
    total = 0
    for source in sources:
        print(f"\n{source['name']}")
        try: videos = list_videos(source, args.videos)
        except Exception as error:
            print(f"  Source unavailable: {error}"); continue
        source_total = 0
        for number, video in enumerate(videos, start=1):
            added = []
            try:
                comments = downloader.get_comments_from_url(video["url"], sort_by=sort_order)
                for index, comment in enumerate(comments, start=1):
                    if index > args.comments: break
                    row = make_row(comment, source, video)
                    if not row or row["comment_id"] in seen_ids: continue
                    key = duplicate_key(row["text"])
                    if args.dedupe_text and key in seen_text: continue
                    seen_ids.add(row["comment_id"]); seen_text.add(key); added.append(row)
                if added: write_rows(output, added)
                source_total += len(added); total += len(added)
                print(f"  {number}/{len(videos)} {video['title']}: {len(added)} comments")
            except Exception as error: print(f"  Skipped {video['url']}: {error}")
            time.sleep(1)
        print(f"  Added: {source_total}")
    print(f"\nFinished. Added {total} comments to {output}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Collect public YouTube comments for Project 2A.")
    parser.add_argument("--videos", type=int, default=40, help="Maximum videos per source (default: 40).")
    parser.add_argument("--comments", type=int, default=300, help="Maximum comments per video (default: 300).")
    parser.add_argument("--dedupe-text", action="store_true", help="Skip identical comment text across videos.")
    parser.add_argument("--fresh", action="store_true", help="Start a new CSV instead of appending.")
    parser.add_argument("--recent", action="store_true", help="Sort by recent comments; popular is the default.")
    args = parser.parse_args()
    if args.videos < 1 or args.comments < 1: parser.error("--videos and --comments must be positive.")
    collect(args)

if __name__ == "__main__": main()
