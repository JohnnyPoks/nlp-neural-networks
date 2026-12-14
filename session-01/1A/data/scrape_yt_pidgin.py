#!/usr/bin/env python3
"""Pull authentic Cameroonian Pidgin / code-switched comments from @WALLANG.237 & YouTube.

Uses `youtube-comment-downloader` (no API key, no login) with Cameroonian Pidgin
orthography and grammar markers (`asweh`, `di`, `na`, `make`, `juh`, `ya`, `dey`,
`wahala`, `abeg`, `tori`, `una`, etc.) while blocking English `don't` false positives.

Usage:
  pip install youtube-comment-downloader
  python scrape_yt_pidgin.py --out yt_pidgin_candidates.txt
  python scrape_yt_pidgin.py --url "https://www.youtube.com/watch?v=VIDEO_ID" --out yt_pidgin_candidates.txt
  python scrape_yt_pidgin.py --dump-all --limit-per-video 80 --out yt_all_raw.txt
"""

from __future__ import annotations

import argparse
import re
from itertools import islice
from pathlib import Path

DEFAULT_VIDEO_URLS = [
    "https://www.youtube.com/watch?v=LpxnWhQytL8",  # WALLANG 237 - Pidgin News (16 Oct 2026)
    "https://www.youtube.com/watch?v=RXPHR6Q1ONo",  # WALLANG 237 - Pidgin News (23 Sep 2026)
    "https://www.youtube.com/watch?v=vvhuuCL_aF0",  # WALLANG 237 - Pidgin News (14 Aug 2026)
    "https://www.youtube.com/watch?v=tNX7jtjW3eE",  # WALLANG 237 - Pidgin News (7 Aug 2026)
    "https://www.youtube.com/watch?v=mxTjFyngDGM",  # WALLANG 237 - Pidgin News (13 Jul 2026)
    "https://www.youtube.com/watch?v=4S_Q9nU47Jg",  # WALLANG 237 - Pidgin News (17 Apr 2026)
    "https://www.youtube.com/watch?v=C9-KwaPjYzo",  # WALLANG 237 - Pidgin News (26 Dec 2025)
    "https://www.youtube.com/watch?v=YR5dPXCpVpY",  # WALLANG 237 - Bamenda update
    "https://www.youtube.com/watch?v=0_aqQh_YekQ",  # mercy daray - Yango & Douala Pidgin vlog
]

PIDGIN_MARKERS = (
    r"\basweh\b",
    r"\baswe\b",
    r"\babeg\b",
    r"\bwahala\b",
    r"\bdey\b",
    r"\bno\s+dey\b",
    r"\bno\s+be\b",
    r"\bno\s+get\b",
    r"\bdon\b(?!\s*['’]t\b)",
    r"\bdi\b",
    r"\bna\b",
    r"\bjuh\b",
    r"\bjus\b",
    r"\bmake\s+(?:we|dem|god|government|gov|dis|di|una|wuna|you|i)\b",
    r"\bya\b",
    r"\bsabi\b",
    r"\bpikin\b",
    r"\bchop\b",
    r"\btchop\b",
    r"\bwaka\b",
    r"\bwetin\b",
    r"\bcomot\b",
    r"\bhafa\b",
    r"\bhow\s+far\b",
    r"\bbohs\b",
    r"\bmola\b",
    r"\bmassa\b",
    r"\bashia\b",
    r"\btori\b",
    r"\bpipo\b",
    r"\buna\b",
    r"\bwuna\b",
    r"\bgo\s+fit\b",
    r"\bwell\s+well\b",
)

FR_WORDS = (
    "mais",
    "avec",
    "pour",
    "dans",
    "pas",
    "trop",
    "très",
    "merci",
    "vraiment",
    "chez",
    "pays",
    "c'est",
    "nous",
    "vous",
)

EN_WORDS = (
    "the",
    "this",
    "that",
    "very",
    "good",
    "bad",
    "people",
    "money",
    "price",
    "service",
    "because",
    "when",
    "they",
    "cameroon",
)


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def is_pidgin_or_code_switched(text: str) -> bool:
    low = text.lower()
    words = low.split()
    if len(words) < 3 or len(text) > 400:
        return False
    if sum(1 for pat in PIDGIN_MARKERS if re.search(pat, low)) >= 1:
        return True
    fr_hits = sum(1 for w in FR_WORDS if re.search(rf"\b{re.escape(w)}\b", low))
    en_hits = sum(1 for w in EN_WORDS if re.search(rf"\b{re.escape(w)}\b", low))
    return fr_hits >= 2 and en_hits >= 2


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch authentic Cameroonian Pidgin / code-switched comments from YouTube."
    )
    parser.add_argument(
        "--url",
        action="append",
        dest="urls",
        help="YouTube video URL (repeatable). Defaults to @WALLANG.237 & Pidgin videos.",
    )
    parser.add_argument(
        "--limit-per-video",
        type=int,
        default=250,
        help="Max top comments to inspect per video (default: 250).",
    )
    parser.add_argument(
        "--dump-all",
        action="store_true",
        help="Save all short comments without filtering so you can pick manually.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("yt_pidgin_candidates.txt"),
        help="Output text file (one comment per line, ready to curate and import).",
    )
    args = parser.parse_args()

    try:
        from youtube_comment_downloader import SORT_BY_POPULAR, YoutubeCommentDownloader
    except ImportError as exc:
        raise SystemExit(
            "Install youtube-comment-downloader first:\n  pip install youtube-comment-downloader"
        ) from exc

    downloader = YoutubeCommentDownloader()
    urls = args.urls or DEFAULT_VIDEO_URLS
    seen: set[str] = set()
    kept: list[str] = []

    for url in urls:
        print(f"Scanning comments on {url} ...")
        try:
            stream = downloader.get_comments_from_url(url, sort_by=SORT_BY_POPULAR)
            for comment in islice(stream, args.limit_per_video):
                txt = normalize_text(str(comment.get("text") or ""))
                key = txt.lower()
                if not txt or key in seen:
                    continue
                if args.dump_all:
                    if 3 <= len(txt.split()) <= 80:
                        seen.add(key)
                        kept.append(txt)
                elif is_pidgin_or_code_switched(txt):
                    seen.add(key)
                    kept.append(txt)
        except Exception as exc:
            print(f"  [warning] skipped {url}: {exc}")

    args.out.write_text("\n".join(kept) + ("\n" if kept else ""), encoding="utf-8")
    print(f"Saved {len(kept)} candidate Pidgin / code-switched comments to {args.out}.")
    print("Keep your best 40 AS-IS (positive, negative, neutral), then run:")
    print(
        f"  python scrape_cm_reviews.py --import-paste {args.out} "
        "--group pidgin_cs --source-label youtube_wallang237_pidgin --out reviews_80_fr_en.csv"
    )


if __name__ == "__main__":
    main()