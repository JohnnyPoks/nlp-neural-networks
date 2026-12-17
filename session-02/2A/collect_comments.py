#!/usr/bin/env python3
"""Collect public YouTube comments for MCF683 Project 2A.

Install:
    python -m pip install -r requirements-collector.txt

Run:
    python collect_comments.py
    python collect_comments.py --max-videos-per-source 30 --limit-per-video 500
    python collect_comments.py --source-config sources.json --out project_2a_comments.csv
    python collect_comments.py --dedupe-text

The script enumerates videos from configured YouTube playlists/channel pages with
yt-dlp, then reads public comments with youtube-comment-downloader. Language
labels are heuristic suggestions and must be manually checked.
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
from typing import Iterable

FIELDS = ["comment_id", "text", "language_mix", "source_basis"]
LANGUAGES = ("Mostly French", "Mostly English", "Mostly Pidgin", "Mixed", "Needs review")

# Common Cameroonian Pidgin forms. These are deliberately weighted more heavily
# than generic English words; still, context and spelling variation can fool them.
PIDGIN_PHRASES = (
    "no be", "e no", "e don", "e dey", "e go", "dem don", "dem dey",
    "una", "wuna", "wetin", "abeg", "wahala", "how far", "na so",
    "na wa", "make una", "make we", "i don", "you sabi", "you no",
    "i no sabi", "di go", "dey", "don", "fit", "sef", "sef sef",
    "pikin", "small time", "troway", "comot", "ashia", "chop",
    "nyanga", "mumu", "oga", "oga at the top", "na", "aswear",
    "asweari", "aswear eh", "una know", "e be like", "e mean say",
    "the thing", "for where", "for here", "for there", "go dey",
    "make e", "i beg", "wetin happen", "which kind",
)
PIDGIN_WORDS = {
    "abeg", "wahala", "wetin", "wuna", "una", "sabi", "pikin", "troway",
    "comot", "ashia", "dey", "sef", "chop", "nyanga", "mumu", "oga",
    "na", "don", "fit", "di", "dem", "una", "small", "go", "e",
}
FRENCH_WORDS = {
    "je", "tu", "il", "elle", "nous", "vous", "ils", "elles", "est", "suis",
    "sont", "pas", "avec", "pour", "dans", "mais", "donc", "que", "qui",
    "quoi", "comment", "merci", "bonjour", "bonsoir", "très", "tres",
    "c'est", "ça", "ca", "les", "des", "une", "un", "le", "la", "du",
    "mon", "ma", "mes", "votre", "nous", "fait", "faire", "avoir", "être",
    "etre", "même", "meme", "aussi", "bien", "vraiment", "cameroun",
}
ENGLISH_WORDS = {
    "the", "is", "are", "was", "were", "you", "your", "they", "them",
    "this", "that", "with", "for", "from", "have", "has", "had", "what",
    "when", "where", "why", "how", "good", "great", "please", "thanks",
    "thank", "hello", "because", "but", "and", "not", "don't", "can't",
    "will", "would", "should", "people", "government", "news", "today",
}
FRENCH_ACCENTS = re.compile(r"[àâçéèêëîïôùûüÿœæ]", re.I)
WORD_RE = re.compile(r"[a-zà-ÿ']+", re.I)


def normalise_text(value: str) -> str:
    value = (value or "").replace("\u200b", " ")
    return re.sub(r"\s+", " ", value).strip()


def detect_language_mix(text: str) -> tuple[str, str]:
    """Return a conservative heuristic label and a short explanation."""
    low = normalise_text(text).casefold()
    words = WORD_RE.findall(low)
    if len(words) < 2:
        return "Needs review", "Too little text for a reliable language guess"

    pidgin_phrase_hits = sum(1 for phrase in PIDGIN_PHRASES if re.search(
        rf"(?<!\w){re.escape(phrase)}(?!\w)", low
    ))
    pidgin_word_hits = sum(1 for word in words if word in PIDGIN_WORDS)
    fr_hits = sum(1 for word in words if word in FRENCH_WORDS)
    en_hits = sum(1 for word in words if word in ENGLISH_WORDS)
    accent_bonus = 2 if FRENCH_ACCENTS.search(low) else 0

    # Pidgin indicators carry extra weight because Pidgin uses many English
    # surface forms and a basic English detector otherwise over-labels it.
    pidgin_score = pidgin_phrase_hits * 3 + pidgin_word_hits * 1.5
    french_score = fr_hits + accent_bonus
    english_score = en_hits

    # Explicit Pidgin constructions can establish a Pidgin-dominant label.
    if pidgin_phrase_hits >= 2 or pidgin_score >= 4:
        if french_score >= 3 or english_score >= 4:
            return "Mixed", "Pidgin markers alongside French/English markers"
        return "Mostly Pidgin", "Several Cameroonian Pidgin markers detected"

    total = french_score + english_score + pidgin_score
    if total < 2:
        return "Needs review", "Not enough language-specific evidence"

    active = sum(score >= 2.5 for score in (french_score, english_score, pidgin_score))
    if active >= 2:
        return "Mixed", "Markers from more than one language group"

    if french_score > english_score and french_score >= 2:
        return "Mostly French", "French vocabulary/orthography markers dominate"
    if english_score > french_score and english_score >= 2:
        return "Mostly English", "English vocabulary markers dominate"
    if pidgin_score >= 2:
        return "Mostly Pidgin", "Pidgin markers detected"
    return "Needs review", "Language signals are weak or ambiguous"


def video_entries(source: dict, max_videos: int) -> list[dict]:
    try:
        from yt_dlp import YoutubeDL
    except ImportError as error:
        raise RuntimeError("Missing yt-dlp. Install requirements-collector.txt first.") from error

    url = source["url"]
    kind = source.get("type", "playlist")
    if kind == "video":
        return [{"id": extract_video_id(url), "url": url, "title": source.get("name", url)}]
    options = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": "in_playlist",
        "ignoreerrors": True,
        "playlistend": max_videos,
        "skip_download": True,
    }
    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=False)
    if not info:
        return []
    entries = []
    for item in info.get("entries") or []:
        if not item:
            continue
        video_id = item.get("id")
        if not video_id:
            continue
        entries.append({
            "id": video_id,
            "url": item.get("url") or f"https://www.youtube.com/watch?v={video_id}",
            "title": item.get("title") or video_id,
        })
    return entries


def extract_video_id(url: str) -> str:
    match = re.search(r"(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{6,})", url)
    if not match:
        raise ValueError(f"Could not identify a YouTube video ID in: {url}")
    return match.group(1)


def load_existing(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        missing = set(FIELDS) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(
                f"{path} has an incompatible header. Expected columns: {', '.join(FIELDS)}. "
                "Use a new --out path or back up the old file."
            )
        return list(reader)


def write_csv(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({field: row.get(field, "") for field in FIELDS} for row in rows)


def comment_identifier(video_id: str, raw_id: str, text: str) -> str:
    basis = f"{video_id}|{raw_id or text}"
    return hashlib.sha256(basis.encode("utf-8")).hexdigest()[:20]


def collect_comments(
    sources: list[dict],
    max_videos: int,
    limit_per_video: int,
    dedupe_text: bool,
    delay: float,
) -> list[dict]:
    try:
        from youtube_comment_downloader import SORT_BY_POPULAR, YoutubeCommentDownloader
    except ImportError as error:
        raise RuntimeError(
            "Missing youtube-comment-downloader. Install requirements-collector.txt first."
        ) from error

    downloader = YoutubeCommentDownloader()
    collected: list[dict] = []
    seen_text: set[str] = set()
    for source in sources:
        label = source.get("name", source.get("url", "YouTube source"))
        print(f"\n=== {label} ===")
        try:
            videos = video_entries(source, max_videos)
        except Exception as error:
            print(f"  Could not list videos: {error}")
            continue
        print(f"  Videos found: {len(videos)}")
        for video in videos:
            video_url = video["url"]
            video_id = video["id"]
            print(f"  Reading: {video.get('title', video_id)}")
            try:
                stream = downloader.get_comments_from_url(
                    video_url, sort_by=SORT_BY_POPULAR
                )
                count = 0
                for comment in stream:
                    if count >= limit_per_video:
                        break
                    text = normalise_text(str(comment.get("text", "")))
                    if not text:
                        continue
                    # Ignore likely non-linguistic reactions; retain short replies
                    # when they contain enough text to review manually.
                    if len(WORD_RE.findall(text)) < 2:
                        continue
                    key = text.casefold()
                    if dedupe_text and key in seen_text:
                        continue
                    seen_text.add(key)
                    language, _reason = detect_language_mix(text)
                    comment_id = comment_identifier(
                        video_id, str(comment.get("cid", "")), text
                    )
                    basis = (
                        f"YouTube | {label} | {video.get('title', video_id)} | {video_url}"
                    )
                    collected.append({
                        "comment_id": comment_id,
                        "text": text,
                        "language_mix": language,
                        "source_basis": basis,
                    })
                    count += 1
                print(f"    Comments collected: {count}")
            except Exception as error:
                print(f"    Could not read comments for this video: {error}")
            if delay > 0:
                time.sleep(delay)
    return collected


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect Cameroonian YouTube comments for Project 2A.")
    parser.add_argument("--source-config", type=Path, default=Path(__file__).with_name("sources.json"))
    parser.add_argument("--out", type=Path, default=Path(__file__).with_name("project_2a_comments.csv"))
    parser.add_argument("--max-videos-per-source", type=int, default=40)
    parser.add_argument("--limit-per-video", type=int, default=300)
    parser.add_argument("--delay", type=float, default=1.0, help="Pause between videos in seconds.")
    parser.add_argument("--dedupe-text", action="store_true", help="Skip identical comment text across videos.")
    parser.add_argument("--replace", action="store_true", help="Replace the output file instead of appending.")
    args = parser.parse_args()

    if args.max_videos_per_source < 1 or args.limit_per_video < 1:
        parser.error("Video and comment limits must be positive.")
    try:
        config = json.loads(args.source_config.read_text(encoding="utf-8"))
        sources = config.get("sources", [])
        if not sources:
            raise ValueError("No sources found in the configuration file.")
        new_rows = collect_comments(
            sources, args.max_videos_per_source, args.limit_per_video,
            args.dedupe_text, args.delay
        )
        old_rows = [] if args.replace else load_existing(args.out)
        existing_ids = {row["comment_id"] for row in old_rows}
        added = [row for row in new_rows if row["comment_id"] not in existing_ids]
        all_rows = old_rows + added
        write_csv(args.out, all_rows)
    except KeyboardInterrupt:
        print("\nCollection interrupted before the CSV was saved. Re-run the collector to complete the collection.")
        sys.exit(130)
    except Exception as error:
        parser.exit(1, f"Error: {error}\n")

    print("\nCollection summary")
    print(f"New rows added: {len(added)}")
    print(f"Rows in CSV: {len(all_rows)}")
    counts = {label: 0 for label in LANGUAGES}
    for row in all_rows:
        counts[row["language_mix"]] = counts.get(row["language_mix"], 0) + 1
    for label, count in counts.items():
        print(f"{label}: {count}")
    print(f"\nSaved to: {args.out.resolve()}")
    print("Language groups are suggestions. Review them manually before analysis.")


if __name__ == "__main__":
    main()
