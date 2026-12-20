# Project 5B — What the Newspapers Taught the Model

## Objective
Train 100-dimensional Word2Vec embeddings on a corpus of Cameroonian news and audit associations that may be learned from press coverage.

## Handbook requirements

1. Assemble at least **10,000 Cameroonian news sentences**. Respect site terms, rate-limit collection and record sources.
2. Train Word2Vec with 100 dimensions.
3. Select three association axes (for example occupation/gender, region/development-and-conflict, or profession/age) and define word lists for each.
4. Measure cosine similarity systematically and report numeric tables.
5. Run analogy tests in both directions and discuss asymmetry.
6. Repeat the same measurements using English GloVe and distinguish local patterns from patterns shared with the English baseline.
7. Write a two-page finding for the media-monitoring organisation with implications and a recommendation.

## Suggested files

- `notebook.ipynb` — corpus preparation, Word2Vec training, association and analogy measurements.
- `report.md` — findings, limitations and recommendation.
- `data/` — corpus if redistribution is permitted; otherwise collection scripts and source manifest.
- `analysis/` — axis word lists and measurement outputs.

Treat measured associations as patterns in the collected news corpus, not proof that a group or region has the associated trait. Discuss corpus composition and potential reporting bias.
