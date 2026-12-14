# Project 1A data

## Files

- `project_1a_template.csv` — empty CSV template showing the dataset columns.
- `project_1a_reviews.csv` — the collected dataset currently used by the notebook.
- `collect_reviews.py` — one script for collecting Google Play reviews or YouTube comments.

## Dataset

Current collection: 155 entries.

| Language group | Count | Source |
|---|---:|---|
| French | 40 | Google Play reviews for Glotelho |
| English | 40 | Google Play reviews for Glotelho |
| Pidgin/code-switched | 75 | Public YouTube comments from WALLANG.237 |

The YouTube comments are audience comments on a news channel. Many discuss public events or address the presenter, rather than reviewing a product. Keep this source distinction in mind when interpreting the sentiment results.

## Collect more text

Install the relevant package:

```bash
pip install google-play-scraper youtube-comment-downloader
```

Collect Play Store reviews:

```bash
python session-01/1A/data/collect_reviews.py --source playstore --language both --count 100
```

Collect YouTube comments from a video you choose:

```bash
python session-01/1A/data/collect_reviews.py --source youtube --url "https://www.youtube.com/watch?v=VIDEO_ID"
```

You can repeat `--url` to collect from more than one video. Use `--keep-all` if you want to inspect all comments rather than only comments that match the script's Pidgin/code-switching markers.

The script appends new unique comments to the output CSV. Check the language group manually before using the data.

## Labels

`suggested_label` contains draft sentiment suggestions. Review each suggestion and enter the confirmed label in `label_annotator_1`. A second independent annotator can use `label_annotator_2`. Use only confirmed human labels as reference labels for evaluation.

Remove usernames, personal names and location details from comment text before publishing a dataset. Do not treat the suggested labels as independent human annotations.
