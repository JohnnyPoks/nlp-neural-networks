# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project uses public YouTube comments to study text cleaning and tokenisation across four language groups.

## Files
- `project_2a_comments.csv` — collected comments.
- `sources.json` — YouTube sources.
- `collect_comments.py` — comment collector.
- `language_detector.py` — language-mix suggestions.
- `test_language_detector.py` — detector tests.
- `requirements-collector.txt` — collector dependencies.
- `notebook.ipynb` — cleaning, tokenisation and OOV analysis.
- `report.md` — findings.

## Install and collect
Run from this folder:

```bash
python -m pip install -r requirements-collector.txt
python collect_comments.py
```

The collector reads the configured sources and keeps comment text unchanged. Cleaning happens in the notebook. It appends to the existing CSV and avoids adding an already-seen comment ID.

Optional arguments:

```bash
python collect_comments.py --videos 60 --comments 500
python collect_comments.py --dedupe-text
python collect_comments.py --fresh
python collect_comments.py --recent
```

- `--videos`: maximum videos per source (default 40).
- `--comments`: maximum comments per video (default 300).
- `--dedupe-text`: skip identical text across videos.
- `--fresh`: start a new CSV instead of appending.
- `--recent`: sort by recent comments; popular is the default.

## Language labels
The detector suggests Mostly French, Mostly English, Mostly Pidgin, Mixed or Needs review. These suggestions are based on vocabulary and common language patterns. Review and correct the labels manually before running the notebook. The final dataset must use the four handbook groups.

## Dependencies
Install the packages in `requirements-collector.txt`. The collector uses yt-dlp to list videos and youtube-comment-downloader to read public comments.

## Notes
- The sample comes from the configured YouTube sources and is not representative of all Cameroonian social media.
- Some videos may be unavailable or have comments disabled.
- `source_basis` keeps the source, video title and URL for traceability.
- The handbook requires 500 comments in the final analysis, including 100 held out for evaluation. Review the larger collection before selecting the final sample.
