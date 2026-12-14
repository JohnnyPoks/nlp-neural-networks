# Project 1A — Does this model work here?

This project tests a ready-made sentiment model on text collected from Cameroon. No model is trained.

## Dataset

The dataset currently contains 155 entries:

| Language group | Count | Source |
|---|---:|---|
| French | 40 | Glotelho Google Play reviews |
| English | 40 | Glotelho Google Play reviews |
| Pidgin/code-switched | 75 | Public YouTube comments from WALLANG.237 |

The French and English entries are app reviews. Facebook and TikTok searches did not provide a practical source of Pidgin comments, so public comments on a Cameroonian YouTube news channel were used for the Pidgin group. These are audience comments rather than product reviews. This difference should be kept in mind when interpreting the results.

## Files

- `notebook.ipynb` — runs the sentiment model and evaluates its predictions.
- `project_1a_reviews.csv` — collected text and working sentiment labels.
- `collect_reviews.py` — collects Google Play reviews and YouTube comments.
- `report.md` — summary of the results and recommendation.

## Run the notebook

Open the repository in VS Code, select a Python/Jupyter environment, open this notebook and run the cells from top to bottom. The first setup cell installs the required libraries.

The notebook can be run from the repository root or from this folder. It saves the metrics, incorrect predictions and run details beside the CSV.

## Collect more text

Install the scraper packages:

```bash
pip install google-play-scraper youtube-comment-downloader
```

Run these commands from the repository root:

```bash
python session-01/1A/collect_reviews.py --source playstore --language both --count 100 --out session-01/1A/project_1a_reviews.csv
python session-01/1A/collect_reviews.py --source youtube --url "https://www.youtube.com/watch?v=VIDEO_ID" --out session-01/1A/project_1a_reviews.csv
```

The collector adds new unique entries. Check the language group and sentiment label of new entries before running the notebook. The labels already in the CSV are working reference labels, so review them before treating the evaluation scores as definitive.
