#!/usr/bin/env python3
"""List Pidgin words most fragmented by the multilingual baseline."""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

BASELINE = "FacebookAI/xlm-roberta-base"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", type=Path, default=Path("data/test.csv"))
    parser.add_argument("--output", type=Path, default=Path("tokenizers/xlmr_split_examples.csv"))
    parser.add_argument("--baseline", default=BASELINE)
    parser.add_argument("--limit", type=int, default=60)
    args = parser.parse_args()

    try:
        from transformers import AutoTokenizer
    except ImportError as exc:
        raise SystemExit("Install requirements first: pip install -r requirements.txt") from exc

    counts = Counter()
    with args.test.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for word in row["text"].split():
                pieces = AutoTokenizer.from_pretrained(args.baseline).tokenize(word)
                if len(pieces) > 1:
                    counts[word] += 1

    tokenizer = AutoTokenizer.from_pretrained(args.baseline)
    rows = []
    for word, frequency in counts.most_common(args.limit):
        rows.append({"word": word, "frequency": frequency,
                     "xlmr_pieces": " | ".join(tokenizer.tokenize(word)),
                     "piece_count": len(tokenizer.tokenize(word))})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["word", "frequency", "xlmr_pieces", "piece_count"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} fragmented word types to {args.output}")


if __name__ == "__main__":
    main()
