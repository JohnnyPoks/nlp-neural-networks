#!/usr/bin/env python3
"""Collect and organize 120 Cameroonian e-commerce reviews (40 fr, 40 en, 40 pidgin_cs).

Why Google Play + paste import instead of raw marketplace HTML?
  On iziway.cm and glotelho.cm product pages, only verified past buyers can post
  reviews, so nearly all product pages have zero public review text. By contrast,
  Glotelho's Android apps (`com.glotelho.ecommerce` and `cm.glotelho.glotelho_pay`)
  host hundreds of real Cameroonian customer reviews in French, English, and
  mixed/colloquial phrasing accessible via `google-play-scraper`.

Usage:
  pip install google-play-scraper
  python scrape_cm_reviews.py --out reviews_raw.csv
  python scrape_cm_reviews.py --import-paste fb_comments.txt --group pidgin_cs --out reviews_raw.csv
  python scrape_cm_reviews.py --status reviews_raw.csv
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Iterable

DEFAULT_PLAY_APPS = [
    "com.glotelho.ecommerce",
    "cm.glotelho.glotelho_pay",
]

CSV_FIELDS = [
    "id",
    "text",
    "language_group",  # fr | en | pidgin_cs (verify manually before scoring)
    "source_url",
    "label_annotator_1",  # positive | negative | neutral
    "label_annotator_2",  # positive | negative | neutral
    "error_category",  # fill during Step 5 for misclassified items
    "notes",
]

TARGET_PER_GROUP = 40

PIDGIN_AND_CAMFRANGLAIS_MARKERS = {
    "abeg",
    "wahala",
    "dey",
    "no dey",
    "don",
    "sabi",
    "pikin",
    "chop",
    "waka",
    "kolo",
    "na",
    "wetin",
    "comot",
    "sharp",
    "mbout",
    "njomba",
    "massa",
    "mola",
    "ashia",
    "how far",
    "no be",
    "e fine",
    "e bad",
    "go fit",
    "tchop",
    "ndolo",
}

FRENCH_MARKERS = {
    "livraison",
    "merci",
    "produit",
    "produits",
    "très",
    "tres",
    "bon",
    "bonne",
    "rapide",
    "batterie",
    "téléphone",
    "telephone",
    "commande",
    "reçu",
    "recu",
    "qualité",
    "qualite",
    "prix",
    "chargeur",
    "écran",
    "ecran",
    "vendeur",
    "appli",
    "application",
    "service",
    "paiement",
    "compte",
    "super",
    "parfait",
    "mais",
    "avec",
    "pour",
    "dans",
    "pas",
}

ENGLISH_MARKERS = {
    "delivery",
    "phone",
    "battery",
    "good",
    "fast",
    "charger",
    "screen",
    "price",
    "received",
    "quality",
    "original",
    "order",
    "ordering",
    "seller",
    "working",
    "broken",
    "app",
    "nice",
    "expensive",
    "please",
    "guys",
    "transport",
    "item",
    "very",
    "with",
    "they",
    "not",
}


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def guess_language_group(text: str, hint_lang: str | None = None) -> str:
    """Initial bucket guess; verify all 120 rows by hand before Step 4."""
    low = f" {text.lower()} "
    pidgin_hits = sum(
        1 for m in PIDGIN_AND_CAMFRANGLAIS_MARKERS if re.search(rf"\b{re.escape(m)}\b(?!\s*['’]t\b)", low)
    )
    fr_hits = sum(1 for m in FRENCH_MARKERS if re.search(rf"\b{re.escape(m)}\b(?!\s*['’]t\b)", low))
    en_hits = sum(1 for m in ENGLISH_MARKERS if re.search(rf"\b{re.escape(m)}\b(?!\s*['’]t\b)", low))

    if pidgin_hits >= 1 or (fr_hits >= 2 and en_hits >= 2):
        return "pidgin_cs"
    if fr_hits > en_hits:
        return "fr"
    if en_hits > fr_hits:
        return "en"
    if hint_lang in ("fr", "en"):
        return hint_lang
    return "fr"


def load_existing_rows(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.exists():
        return []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save_rows(csv_path: Path, rows: Iterable[dict[str, str]]) -> None:
    row_list = list(rows)
    for idx, row in enumerate(row_list, start=1):
        row["id"] = str(idx)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for row in row_list:
            writer.writerow({field: row.get(field, "") for field in CSV_FIELDS})


def print_status(rows: list[dict[str, str]]) -> None:
    counts = {"fr": 0, "en": 0, "pidgin_cs": 0, "other": 0}
    for row in rows:
        grp = row.get("language_group", "")
        counts[grp if grp in counts else "other"] += 1
    print(f"Total rows saved: {len(rows)} (target: {TARGET_PER_GROUP * 3})")
    for grp in ("fr", "en", "pidgin_cs"):
        need = max(0, TARGET_PER_GROUP - counts[grp])
        print(f"  {grp:10s}: {counts[grp]:3d} / {TARGET_PER_GROUP} (need {need} more)")
    if counts["other"]:
        print(f"  {'other':10s}: {counts['other']:3d}")


def append_unique(
    existing: list[dict[str, str]],
    new_items: Iterable[dict[str, str]],
) -> int:
    seen = {normalize_text(r.get("text", "")).lower() for r in existing}
    added = 0
    for item in new_items:
        text = normalize_text(item.get("text", ""))
        key = text.lower()
        if not text or key in seen:
            continue
        seen.add(key)
        existing.append(
            {
                "id": "",
                "text": text,
                "language_group": item.get("language_group") or guess_language_group(text),
                "source_url": item.get("source_url", ""),
                "label_annotator_1": "",
                "label_annotator_2": "",
                "error_category": "",
                "notes": item.get("notes", ""),
            }
        )
        added += 1
    return added


def fetch_play_store_reviews(
    app_ids: list[str],
    count_per_lang: int,
    country: str = "cm",
) -> list[dict[str, str]]:
    """Fetch public Google Play reviews for Cameroonian e-commerce apps."""
    try:
        from google_play_scraper import Sort, reviews
    except ImportError as exc:
        raise SystemExit(
            "Install google-play-scraper first:\n  pip install google-play-scraper"
        ) from exc

    collected: list[dict[str, str]] = []
    for app_id in app_ids:
        store_url = f"https://play.google.com/store/apps/details?id={app_id}"
        for lang in ("fr", "en"):
            print(f"Fetching up to {count_per_lang} '{lang}' reviews for {app_id} ({country})...")
            try:
                batch, _ = reviews(
                    app_id,
                    lang=lang,
                    country=country,
                    sort=Sort.NEWEST,
                    count=count_per_lang,
                )
            except Exception as exc:
                print(f"  [warning] {app_id} ({lang}): {exc}", file=sys.stderr)
                continue
            kept = 0
            for item in batch:
                content = normalize_text(str(item.get("content") or ""))
                # Keep substantive short customer texts (skip 1-word "ok" or essays).
                if len(content.split()) < 3 or len(content) > 500:
                    continue
                score = item.get("score", "")
                collected.append(
                    {
                        "text": content,
                        "language_group": guess_language_group(content, hint_lang=lang),
                        "source_url": f"{store_url}&hl={lang}",
                        "notes": f"play_stars={score}",
                    }
                )
                kept += 1
            print(f"  kept {kept} reviews with 3+ words.")
    return collected


def import_pasted_file(
    paste_path: Path,
    forced_group: str | None,
    source_label: str,
) -> list[dict[str, str]]:
    if not paste_path.exists():
        print(
            f"File not found: {paste_path}\n"
            f"Create '{paste_path}' first with one comment per line (UTF-8), for example:\n"
            f"  Abeg dis charger no dey fast at all\n"
            f"  Le téléphone est arrivé vite mais la batterie chauffe trop",
            file=sys.stderr,
        )
        raise SystemExit(1)

    items: list[dict[str, str]] = []
    for raw_line in paste_path.read_text(encoding="utf-8").splitlines():
        line = normalize_text(raw_line)
        if not line or line.startswith("#"):
            continue
        items.append(
            {
                "text": line,
                "language_group": forced_group or guess_language_group(line),
                "source_url": source_label,
                "notes": "imported_paste",
            }
        )
    return items


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Collect reviews for Project 1A (40 fr, 40 en, 40 pidgin_cs)."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("reviews_raw.csv"),
        help="Output CSV path (appends and deduplicates if file exists).",
    )
    parser.add_argument(
        "--app-id",
        action="append",
        dest="app_ids",
        help="Override default Google Play app package ID(s). Repeatable.",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=150,
        help="Reviews to request per app and language (default: 150).",
    )
    parser.add_argument(
        "--country",
        default="cm",
        help="Two-letter Google Play country code (default: cm).",
    )
    parser.add_argument(
        "--import-paste",
        type=Path,
        help="Import one-comment-per-line text copied from Facebook or classmates.",
    )
    parser.add_argument(
        "--group",
        choices=["fr", "en", "pidgin_cs"],
        help="Assign a fixed language_group when using --import-paste.",
    )
    parser.add_argument(
        "--source-label",
        default="facebook_or_classmate",
        help="Value recorded in source_url for --import-paste rows.",
    )
    parser.add_argument(
        "--status",
        nargs="?",
        const="__USE_OUT__",
        metavar="CSV_PATH",
        help="Print current counts per language group (accepts optional CSV path).",
    )
    args = parser.parse_args()

    csv_path = args.out
    if args.status is not None:
        if args.status != "__USE_OUT__":
            csv_path = Path(args.status)
        print_status(load_existing_rows(csv_path))
        return

    rows = load_existing_rows(csv_path)
    if args.import_paste:
        imported = import_pasted_file(args.import_paste, args.group, args.source_label)
        added = append_unique(rows, imported)
        save_rows(csv_path, rows)
        print(f"Imported {added} new unique comments from {args.import_paste}.")
        print_status(rows)
        return

    app_ids = args.app_ids or DEFAULT_PLAY_APPS
    scraped = fetch_play_store_reviews(app_ids, count_per_lang=args.count, country=args.country)
    added = append_unique(rows, scraped)
    save_rows(csv_path, rows)
    print(f"Added {added} new unique reviews to {csv_path}.")
    print_status(rows)


if __name__ == "__main__":
    main()