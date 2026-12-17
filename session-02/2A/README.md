# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project compares text cleaning and tokenisation on public Cameroonian YouTube comments.

## Files
- `project_2a_comments.csv` — 981 collected comments and their language-mix labels.
- `sources.json` — configured YouTube sources.
- `collect_comments.py` — optional collector for adding more comments.
- `language_detector.py` — rule-based language-label suggestions.
- `test_language_detector.py` — detector tests.
- `requirements-collector.txt` — collector dependencies.
- `notebook.ipynb` — cleaning, tokenisation and OOV analysis.
- `report.md` — project report.

## Run the analysis

Open `notebook.ipynb` in Google Colab or Jupyter and run the cells from top to bottom. The notebook uses the existing CSV; you do not need to run the collector again. It selects a reproducible 500-comment sample from the 981 collected rows, then uses 400 comments to build vocabularies and 100 as held-out data.

## Optional: collect more comments

Only run this if you want to extend the dataset. From this folder:

```bash
python -m pip install -r requirements-collector.txt
python collect_comments.py
```

The collector appends new comments and skips comment IDs already in the CSV. It preserves the collected comment text; cleaning is performed in the notebook.

Optional arguments:

- `--videos 60` — maximum videos per source (default 40).
- `--comments 500` — maximum comments per video (default 300).
- `--dedupe-text` — skip identical comment text across videos.
- `--fresh` — start a new CSV instead of appending.
- `--recent` — sort by recent comments; popular is the default.

## Language labels

The four labels are Mostly French, Mostly English, Mostly Pidgin and Mixed. The current CSV labels were updated with language-pattern rules, including Pidgin grammar and vocabulary. The rules are annotation support, not proof of human annotation. Review the labels with a fluent speaker before describing them as manually verified.

## Notes

- The collection contains public YouTube comments and is not representative of all Cameroonian social media.
- `source_basis` records the source, video title and URL.
- Some comments are short or ambiguous; language labels for these need particular care.
