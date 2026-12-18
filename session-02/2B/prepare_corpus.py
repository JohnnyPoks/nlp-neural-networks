#!/usr/bin/env python3
"""Build a reproducible 2,000-sentence Cameroon Pidgin corpus."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
import re
from pathlib import Path

DATASET_ID = "michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560"
SEED = 42


def clean_sentence(text: str) -> str:
    text = str(text or "").strip()
    text = re.sub(r"\s+", " ", text)
    return text


def sentence_rows_from_comments(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if (row.get("language_mix") or "").strip().casefold() != "pidgin":
                continue
            comment = clean_sentence(row.get("text", ""))
            # Split at clear sentence-ending punctuation; retain unpunctuated
            # comments as single utterances instead of inventing boundaries.
            segments = re.split(r"(?<=[.!?])\\s+", comment)
            for index, segment in enumerate(segments):
                sentence = clean_sentence(segment)
                if len(sentence.split()) >= 3:
                    rows.append({"text": sentence, "source": "youtube_comments",
                                 "source_id": f"{row.get('comment_id', '')}:{index}"})
    return rows


def dataset_rows() -> list[dict]:
    try:
        from datasets import load_dataset
    except ImportError as exc:
        raise SystemExit("Install requirements first: pip install -r requirements.txt") from exc
    data = load_dataset(DATASET_ID, split="train")
    rows = []
    for i, item in enumerate(data):
        sentence = clean_sentence(item.get("wes", ""))
        english = clean_sentence(item.get("eng", ""))
        if len(sentence.split()) < 3:
            continue
        rows.append({"text": sentence, "source": "opus_mt560_parallel",
                     "source_id": str(i), "english_reference": english})
    return rows


def key(text: str) -> str:
    return re.sub(r"\s+", " ", text.casefold()).strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--comments", type=Path, default=Path("../2A/project_2a_comments.csv"))
    parser.add_argument("--output", type=Path, default=Path("data"))
    parser.add_argument("--total", type=int, default=2000)
    parser.add_argument("--min-social", type=int, default=500,
                        help="Require this many YouTube Pidgin comments in the final corpus.")
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()

    if args.total < 2000:
        raise SystemExit("The handbook minimum is 2,000 sentences.")

    print("Loading the Hugging Face Cameroon Pidgin parallel dataset...")
    opus = dataset_rows()
    social = sentence_rows_from_comments(args.comments)
    print(f"Usable candidates: OPUS={len(opus)}, YouTube Pidgin comments={len(social)}")

    rng = random.Random(args.seed)
    # Deduplicate within and across sources, preserving the first source attribution.
    unique = {}
    for row in opus + social:
        k = key(row["text"])
        if k and k not in unique:
            unique[k] = row
    opus = [r for r in unique.values() if r["source"] == "opus_mt560_parallel"]
    social = [r for r in unique.values() if r["source"] == "youtube_comments"]

    if len(social) < args.min_social:
        raise SystemExit(
            f"Only {len(social)} unique Pidgin comments are available; "
            f"need at least {args.min_social}. Collect more with the Project 2A "
            "collector, then rerun this script. No rows have been fabricated."
        )
    if len(opus) + len(social) < args.total:
        raise SystemExit(f"Only {len(opus) + len(social)} unique sentences remain; "
                         f"need {args.total}. Collect more data.")

    # Keep at least the required social-media contribution; fill remaining slots
    # from both sources in proportion to their available sizes.
    social_n = max(args.min_social, round(args.total * len(social) / (len(opus) + len(social))))
    social_n = min(social_n, args.total)
    opus_n = args.total - social_n
    if opus_n > len(opus):
        opus_n = len(opus)
        social_n = args.total - opus_n
    if social_n > len(social) or opus_n > len(opus):
        raise SystemExit("The requested source balance cannot be met with available unique rows.")

    rng.shuffle(opus)
    rng.shuffle(social)
    selected = opus[:opus_n] + social[:social_n]
    rng.shuffle(selected)

    # Split before training. The held-out set is never used to train BPE.
    rng.shuffle(selected)
    test_n = max(1, round(len(selected) * 0.2))
    test_rows, train_rows = selected[:test_n], selected[test_n:]

    args.output.mkdir(parents=True, exist_ok=True)
    fields = ["text", "source", "source_id", "english_reference"]
    for name, rows in [("train.csv", train_rows), ("test.csv", test_rows)]:
        with (args.output / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    manifest = {
        "dataset": DATASET_ID,
        "seed": args.seed,
        "total_sentences": len(selected),
        "train_sentences": len(train_rows),
        "test_sentences": len(test_rows),
        "source_counts": {
            "opus_mt560_parallel": opus_n,
            "youtube_comments": social_n
        },
        "deduplication": "case-insensitive whitespace-normalised exact sentence match",
        "text_policy": "trim and collapse whitespace only; preserve Pidgin spelling and punctuation",
        "note": "English references are retained for audit only and are not used for tokenizer training."
    }
    (args.output / "corpus_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
