# Project 1A — Sentiment Analysis

This project evaluates two ready-made sentiment models on 155 public text entries from Cameroon. No model is trained.

## Results and project files

- [Report](report.md) — dataset, models tested, results, incorrect predictions and limitations.
- [Notebook](notebook.ipynb) — model inference and evaluation for French, English and Pidgin/code-switched text.
- [Dataset](project_1a_reviews.csv) — 155 collected entries with working sentiment labels.
- [Review collection script](collect_reviews.py) — collects public Google Play reviews and YouTube comments.

## Dataset

| Language group | Entries | Source |
|---|---:|---|
| French | 40 | Glotelho Google Play |
| English | 40 | Glotelho Google Play |
| Pidgin/code-switched | 75 | WALLANG.237 YouTube comments |

The Pidgin entries are audience comments on news videos, not product reviews. The sentiment labels are working reference labels and were not independently validated by two human annotators. See the [report](report.md) for the evaluation details and limitations.

## Run the notebook

Open the [Notebook](notebook.ipynb) in Google Colab or a local Jupyter environment. Make sure project_1a_reviews.csv is available in the notebook's working directory, then run the cells from top to bottom. The first setup cell installs the required libraries.

## Collect more text

Install the scraper packages:

```bash
pip install google-play-scraper youtube-comment-downloader
```

Run the collection script from the repository root. See [collect_reviews.py](collect_reviews.py) for the available options and examples. Check the language group and sentiment label of new entries before using them in an evaluation.
