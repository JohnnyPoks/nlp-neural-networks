#!/usr/bin/env python3
"""Prepare a reproducible 2,000-sample Cameroon Pidgin corpus for Project 2B.

The script uses the Pidgin-labelled text already collected for Project 2A and
the 'wes' column of the OPUS MT560 English–Cameroon Pidgin dataset.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
from pathlib import Path

DATASET_ID = "michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560"
SEED = 42


def normalise_whitespace(text: str) -> str:
    """Trim and collapse whitespace without changing Pidgin spelling."""
    return re.sub(r"\\s+", " ", str(text or "")).strip()


def sentence_segments(text: str) -> list[str]:
    """Split only at clear sentence-ending punctuation; keep unpunctuated text."""
    text = normalise_whitespace(text)
    return [
        segment for segment in
        (normalise_whitespace(part) for part in re.split(r"(?<=[.!?])\\s+", text))
        if len(segment.split()) >= 3
    ]


def load_project_2a_pidgin(path: Path) -> list[dict[str, str]]:
    """Extract text from rows manually labelled Pidgin; do not retain identifiers."""
    if not path.exists():
        raise FileNotFoundError(f"Project 2A CSV not found: {path}")
    rows: list[dict[str, str]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if (row.get("language_mix") or "").strip().casefold() != "pidgin":
                continue
            for sentence in sentence_segments(row.get("text", "")):
                rows.append({
                    "text": sentence,
                    "source": "project_2a_youtube_pidgin",
                })
    return rows


def load_opus_pidgin() -> list[dict[str, str]]:
    """Download the public parallel corpus and use only its Cameroon Pidgin column."""
    try:
        from datasets import load_dataset
    except ImportError as exc:
        raise SystemExit("Install notebook requirements first: pip install -r requirements.txt") from exc

    dataset = load_dataset(DATASET_ID, split="train")
    rows: list[dict[str, str]] = []
    for item in dataset:
        sentence = normalise_whitespace(item.get("wes", ""))
        if len(sentence.split()) >= 3:
            rows.append({
                "text": sentence,
                "source": "opus_mt560_wes",
            })
    return rows


def deduplication_key(text: str) -> str:
    return normalise_whitespace(text.casefold())


def build_corpus(comments_path: Path, output_path: Path, manifest_path: Path,
                 total: int = 2000, seed: int = SEED) -> dict:
    if total < 2000:
        raise ValueError("The handbook minimum is 2,000 sentences.")

    social_rows = load_project_2a_pidgin(comments_path)
    opus_rows = load_opus_pidgin()

    # Deduplicate within and across sources. Keep Project 2A text where a duplicate
    # exists so the social-media source is not silently replaced by translated text.
    unique_social: dict[str, dict[str, str]] = {}
    for row in social_rows:
        key = deduplication_key(row["text"])
        if key:
            unique_social.setdefault(key, row)

    unique_opus: dict[str, dict[str, str]] = {}
    for row in opus_rows:
        key = deduplication_key(row["text"])
        if key and key not in unique_social:
            unique_opus.setdefault(key, row)

    if len(unique_social) + len(unique_opus) < total:
        raise RuntimeError(
            f"Only {len(unique_social) + len(unique_opus)} unique samples are available; "
            f"{total} are required. No duplicate or synthetic rows will be added."
        )

    rng = random.Random(seed)
    social = list(unique_social.values())
    opus = list(unique_opus.values())
    rng.shuffle(social)
    rng.shuffle(opus)

    # Retain every unique Project 2A Pidgin sample unless it alone exceeds target.
    selected_social = social[:total]
    remaining = total - len(selected_social)
    selected_opus = opus[:remaining]
    selected = selected_social + selected_opus
    rng.shuffle(selected)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["text", "source"])
        writer.writeheader()
        writer.writerows(selected)

    source_counts: dict[str, int] = {}
    for row in selected:
        source_counts[row["source"]] = source_counts.get(row["source"], 0) + 1

    manifest = {
        "dataset": DATASET_ID,
        "language": "Cameroonian Pidgin English",
        "total_samples": len(selected),
        "source_counts": source_counts,
        "project_2a_pidgin_segments_available": len(unique_social),
        "opus_wes_unique_segments_available": len(unique_opus),
        "selection_seed": seed,
        "deduplication": "case-insensitive exact match after whitespace normalisation",
        "text_policy": "trim and collapse whitespace; preserve spelling, punctuation and informal forms",
        "english_parallel_column": "not used for tokenizer training",
        "note": "Project 2A comments are public YouTube comments; their collection limitations remain applicable."
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comments", type=Path, default=Path("../2A/project_2a_comments.csv"))
    parser.add_argument("--output", type=Path, default=Path("data/project_2b_pidgin.csv"))
    parser.add_argument("--manifest", type=Path, default=Path("data/corpus_manifest.json"))
    parser.add_argument("--total", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    build_corpus(args.comments, args.output, args.manifest, args.total, args.seed)


if __name__ == "__main__":
    main()
