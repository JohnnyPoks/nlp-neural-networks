# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project compares text cleaning and tokenisation on public Cameroonian YouTube comments.

## Dataset
- 981 original comments, retaining the manually corrected labels.
- 327 synthetic Mixed examples built from complete sentence segments taken from differently labelled original comments.
- 1,308 rows in total: 293 French, 341 English, 347 Pidgin and 327 Mixed.

Synthetic examples are marked in `source_basis` with their source comment IDs. They are constructed examples, not naturally collected comments. Original comment text and labels are not changed.

## Files
- `project_2a_comments.csv` — original comments and clearly marked synthetic Mixed examples.
- `sources.json` — configured YouTube sources.
- `collect_comments.py` — optional collector for adding more comments.
- `language_detector.py` — language-pattern suggestions for future collection.
- `test_language_detector.py` — detector tests.
- `requirements-collector.txt` — collector dependencies.
- `notebook.ipynb` — cleaning, tokenisation and OOV analysis.
- `report.md` — project report.

## Run the analysis
Open `notebook.ipynb` in Google Colab or Jupyter and run the cells from top to bottom. It uses the complete CSV. The notebook creates a reproducible split that keeps each synthetic example with its source comments. The expected split is 1,177 vocabulary-building rows and 131 held-out rows.

## Optional: collect more comments
Only run this if you want to extend the original collection:

```bash
python -m pip install -r requirements-collector.txt
python collect_comments.py
```

The collector appends new comments and skips comment IDs already in the CSV. Optional arguments: `--videos`, `--comments`, `--dedupe-text`, `--fresh` and `--recent`.

## Language labels and synthetic data
The four working groups are `French`, `English`, `Pidgin` and `Mixed`. The 981 original comments retain their manually corrected labels. The 327 Mixed rows are synthetic combinations of clauses from the original language groups. Their provenance is recorded in `source_basis`. The language detector is only a suggestion tool; it does not overwrite manually corrected labels.

## Notes
The original comments come from the configured public YouTube sources. The collection is source-dependent and is not representative of all Cameroonian social media. Synthetic examples help test mixed-language tokenisation but cannot be treated as naturally occurring user comments.
