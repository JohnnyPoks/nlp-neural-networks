# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project compares text cleaning and tokenisation on public Cameroonian YouTube comments.

## Files
- `project_2a_comments.csv` — 981 comments with manually corrected language groups.
- `sources.json` — configured YouTube sources.
- `collect_comments.py` — optional collector for adding more comments.
- `language_detector.py` — language-pattern suggestions for future collection.
- `test_language_detector.py` — detector tests.
- `requirements-collector.txt` — collector dependencies.
- `notebook.ipynb` — cleaning, tokenisation and OOV analysis.
- `report.md` — project report.

## Run the analysis
Open `notebook.ipynb` in Google Colab or Jupyter and run the cells from top to bottom. It uses the complete CSV; there is no need to run the collector again. The notebook creates a stratified split of 881 vocabulary-building comments and 100 held-out comments.

## Optional: collect more comments
Only run this if you want to extend the dataset:

```bash
python -m pip install -r requirements-collector.txt
python collect_comments.py
```

The collector appends new comments and skips comment IDs already in the CSV. Optional arguments: `--videos`, `--comments`, `--dedupe-text`, `--fresh` and `--recent`.

## Language labels
The CSV uses three groups: `French`, `English` and `Pidgin`. The two comments previously marked Mixed were assigned to English because English is dominant in both. This is a deliberate adaptation from the handbook's four-bucket scheme and should be explained in the report. The detector is only a suggestion tool; it does not overwrite manually corrected labels.

## Notes
The dataset contains public YouTube comments from the configured sources. It is source-dependent and is not representative of all Cameroonian social media. The `source_basis` column retains the source, video title and URL.
