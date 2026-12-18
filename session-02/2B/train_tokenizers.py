#!/usr/bin/env python3
"""Train BPE tokenizers and compare held-out fertility with XLM-R."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

VOCAB_SIZES = (1000, 4000, 8000)
BASELINE = "FacebookAI/xlm-roberta-base"


def read_texts(path: Path) -> list[str]:
    with path.open(encoding="utf-8", newline="") as f:
        return [r["text"].strip() for r in csv.DictReader(f) if r.get("text", "").strip()]


def fertility(tokenizer, texts: list[str]) -> dict:
    words = sum(len(text.split()) for text in texts)
    tokens = sum(len(tokenizer.encode(text).ids) for text in texts)
    return {"tokens": tokens, "words": words,
            "fertility": round(tokens / words, 4) if words else 0.0}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--train", type=Path, default=Path("data/train.csv"))
    parser.add_argument("--test", type=Path, default=Path("data/test.csv"))
    parser.add_argument("--output", type=Path, default=Path("tokenizers"))
    parser.add_argument("--baseline", default=BASELINE)
    args = parser.parse_args()

    try:
        from tokenizers import Tokenizer, models, pre_tokenizers, trainers, decoders
        from transformers import AutoTokenizer
    except ImportError as exc:
        raise SystemExit("Install requirements first: pip install -r requirements.txt") from exc

    train_texts, test_texts = read_texts(args.train), read_texts(args.test)
    if not train_texts or not test_texts:
        raise SystemExit("Missing train/test corpus. Run prepare_corpus.py first.")

    args.output.mkdir(parents=True, exist_ok=True)
    results = []
    for size in VOCAB_SIZES:
        tokenizer = Tokenizer(models.BPE(unk_token="[UNK]"))
        tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
        tokenizer.decoder = decoders.ByteLevel()
        trainer = trainers.BpeTrainer(
            vocab_size=size,
            min_frequency=2,
            special_tokens=["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]"],
            initial_alphabet=pre_tokenizers.ByteLevel.alphabet()
        )
        tokenizer.train_from_iterator(train_texts, trainer=trainer)
        save_path = args.output / f"cameroon_pidgin_bpe_{size}.json"
        tokenizer.save(str(save_path))
        score = fertility(tokenizer, test_texts)
        results.append({"tokenizer": f"Cameroon Pidgin BPE {size}",
                        "vocab_size_requested": size,
                        "vocab_size_actual": tokenizer.get_vocab_size(),
                        **score})

    baseline = AutoTokenizer.from_pretrained(args.baseline)
    baseline_words = sum(len(text.split()) for text in test_texts)
    baseline_tokens = sum(len(baseline.tokenize(text)) for text in test_texts)
    results.append({
        "tokenizer": args.baseline,
        "vocab_size_requested": None,
        "vocab_size_actual": len(baseline),
        "tokens": baseline_tokens,
        "words": baseline_words,
        "fertility": round(baseline_tokens / baseline_words, 4) if baseline_words else 0.0
    })

    with (args.output / "fertility_results.csv").open("w", encoding="utf-8", newline="") as f:
        fields = ["tokenizer", "vocab_size_requested", "vocab_size_actual",
                  "tokens", "words", "fertility"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
    (args.output / "fertility_results.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
