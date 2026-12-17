# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project compares text cleaning and three tokenisation methods on Cameroonian YouTube comments.

## Dataset
- 981 original comments: 293 French, 341 English and 347 Pidgin.
- 327 synthetic Mixed examples constructed from complete sentence segments from differently labelled original comments.
- 1,308 rows in total.

The original text and labels are retained. Synthetic rows are marked in `source_basis`, with source comment IDs and the train/test partition. They are constructed examples, not naturally collected code-switched comments.

## Main findings
- Whitespace and French spaCy produced the same overall held-out OOV rate: **10.69%**.
- Multilingual XLM-R had the lowest overall held-out OOV rate: **6.00%**.
- French had the highest group OOV rate; Pidgin had the lowest in this dataset.
- The Mixed group is synthetic, so its result cannot be treated as evidence about naturally occurring mixed-language comments.

See `report.md` for the result tables, interpretation, difficult tokens, failure cases and limitations.

## Files
- `project_2a_comments.csv` — original comments plus provenance-marked synthetic Mixed examples.
- `notebook.ipynb` — cleaning, tokenisation and OOV analysis, with saved execution outputs.
- `report.md` — concise project report.
- `sources.json` and `collect_comments.py` — optional collection configuration and script.
- `language_detector.py` and `test_language_detector.py` — optional language-label suggestion helper and its unit tests.
- `requirements-collector.txt` — dependencies for the optional collector.

## Reproduce the analysis
Open `notebook.ipynb` in Google Colab or Jupyter and run all cells from top to bottom. The notebook pins the Python package versions and downloads the French spaCy model and XLM-R tokenizer.

The reproducible split contains 1,177 vocabulary-building rows and 131 held-out rows. Synthetic examples stay in the same partition as all source comments to avoid source-text leakage.

## Optional collector tests
The detector tests are not a required part of the Project 2A tokenisation experiment. They are retained because the optional collector uses the detector to suggest labels for newly collected comments.

Run them with:

```bash
python -m unittest test_language_detector.py
```

## Scope and limitations
The original comments were collected from configured public YouTube channels and playlists. The collection is source-dependent and is not representative of all Cameroonian social media. The synthetic Mixed group is useful for a controlled tokenisation comparison but cannot replace naturally occurring code-switching data.

The original comments were retained as posted; author handles were not stored, but the text was not anonymised at collection. Consent was not obtained and the number of distinct commenters is unknown. This is a limitation against the handbook's data-ethics requirements and should be addressed before any wider redistribution of the raw comments.
