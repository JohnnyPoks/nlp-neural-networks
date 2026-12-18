#!/usr/bin/env python3
"""Build the Project 2B Cameroon Pidgin text/source CSV (2,000 unique rows)."""
from __future__ import annotations

import argparse
import csv
import random
import re
from pathlib import Path

DATASET_ID = "michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560"
SEED = 42


def normalise(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def dedupe_key(text: str) -> str:
    return normalise(text).casefold()


def load_project_2a(path: Path) -> list[dict[str, str]]:
    """Extract text from the existing Project 2A rows labelled Pidgin."""
    if not path.exists():
        raise FileNotFoundError(
            f"Cannot find {path}. Run this script from session-02/2B, "
            "or pass --project-2a with the CSV path."
        )
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for item in csv.DictReader(handle):
            if (item.get("language_mix") or "").strip().casefold() != "pidgin":
                continue
            text = normalise(item.get("text", ""))
            if len(text.split()) >= 3:
                rows.append({"text": text, "source": "project_2a_youtube"})
    return rows


def load_huggingface() -> list[dict[str, str]]:
    """Load the Pidgin 'wes' column from the public Hugging Face dataset."""
    try:
        from datasets import load_dataset
    except ImportError as exc:
        raise SystemExit("Install dependencies first: pip install -r requirements.txt") from exc

    dataset = load_dataset(DATASET_ID, split="train")
    rows = []
    for item in dataset:
        text = normalise(item.get("wes", ""))
        if len(text.split()) >= 3:
            rows.append({"text": text, "source": "opus_mt560_huggingface"})
    return rows


def build(project_2a_path: Path, output_path: Path, total: int, seed: int) -> None:
    if total < 2000:
        raise ValueError("The Project 2B corpus must contain at least 2,000 samples.")

    print("Extracting Project 2A Pidgin comments...")
    social = load_project_2a(project_2a_path)
    print(f"Project 2A Pidgin text candidates: {len(social):,}")

    print(f"Downloading {DATASET_ID} from Hugging Face...")
    hf_rows = load_huggingface()
    print(f"Hugging Face Pidgin text candidates: {len(hf_rows):,}")

    # Deduplicate across both sources while preserving Project 2A attribution
    # when the same text appears in both datasets.
    unique: dict[str, dict[str, str]] = {}
    for row in social + hf_rows:
        key = dedupe_key(row["text"])
        if key:
            unique.setdefault(key, row)

    if len(unique) < total:
        raise RuntimeError(
            f"Only {len(unique):,} unique samples remain after deduplication; "
            f"{total:,} are required. No duplicate or invented samples were added."
        )

    rows = list(unique.values())
    rng = random.Random(seed)
    rng.shuffle(rows)
    selected = rows[:total]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["text", "source"])
        writer.writeheader()
        writer.writerows(selected)

    counts: dict[str, int] = {}
    for row in selected:
        counts[row["source"]] = counts.get(row["source"], 0) + 1

    print("\nDataset created successfully.")
    print(f"Output: {output_path.resolve()}")
    print(f"Unique samples: {len(selected):,}")
    print("Source counts:")
    for source, count in counts.items():
        print(f"  {source}: {count:,}")
    print("Columns: text, source")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-2a", type=Path, default=Path("../2A/project_2a_comments.csv"))
    parser.add_argument("--output", type=Path, default=Path("project_2b_pidgin.csv"))
    parser.add_argument("--total", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    build(args.project_2a, args.output, args.total, args.seed)


if __name__ == "__main__":
    main()
