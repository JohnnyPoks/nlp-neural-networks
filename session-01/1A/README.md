# Project 1A — Does this model work here?

This project tests a ready-made sentiment model on text collected from Cameroon. It does not train a new model.

## Dataset

The current dataset contains 155 entries:

| Language group | Count | Source |
|---|---:|---|
| French | 40 | Glotelho Google Play reviews |
| English | 40 | Glotelho Google Play reviews |
| Pidgin/code-switched | 75 | Public YouTube comments from WALLANG.237 |

The YouTube comments are audience comments on a news channel. They are not all product or service reviews, so this source difference should be mentioned when interpreting the results.

## Files

- `notebook.ipynb` — sentiment model and evaluation.
- `report.md` — one-page findings.
- `data/project_1a_reviews.csv` — collected dataset.
- `data/project_1a_template.csv` — empty CSV template.
- `data/collect_reviews.py` — collector for Google Play reviews and YouTube comments.

## Run

Open the notebook with the working directory set to `session-01/1A`. Run its cells from top to bottom.

To collect more data, install the packages and run one of these commands from the repository root:

```bash
pip install google-play-scraper youtube-comment-downloader
python session-01/1A/data/collect_reviews.py --source playstore --language both --count 100
python session-01/1A/data/collect_reviews.py --source youtube --url "https://www.youtube.com/watch?v=VIDEO_ID"
```

The collector appends new unique entries. Check the language group of each new entry manually.

## Labels

The `suggested_label` column contains AI-assisted draft labels. Review them and enter your confirmed labels in `label_annotator_1`. A second annotator should label the same items independently in `label_annotator_2`. The notebook will not run evaluation until the first label column is completed.

Do not report the draft suggestions as independent human annotations.
