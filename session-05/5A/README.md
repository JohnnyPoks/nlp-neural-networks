# Project 5A — Word Vectors for Cameroonian Pidgin

## Objective
Train and evaluate Word2Vec and FastText embeddings for Cameroonian Pidgin (Kamtok), then compare them with English GloVe as required by the Week 5 handbook.

## Handbook requirements

1. Assemble at least **5,000 Pidgin sentences** and document every source and its size.
2. Normalise spelling and create a mapping table for frequent variants; state the convention used.
3. Train Gensim Word2Vec using skip-gram, 100 dimensions and window 5; train FastText on the same corpus.
4. Prepare 30 similar and 30 unrelated word pairs judged by a Pidgin speaker; evaluate separation.
5. Print nearest neighbours for 15 common words and obtain fluent-speaker ratings (good, mixed or wrong).
6. Plot the top 300 words with t-SNE and identify any defensible clusters.
7. Compare Word2Vec and FastText, including rare-word behaviour and Pidgin word formation.
8. Compare with English GloVe and quantify mismatch on Pidgin words.

## Suggested files

- `notebook.ipynb` — corpus preparation, training, evaluation and plots.
- `report.md` — concise findings and limitations.
- `data/` — corpus only if redistribution is permitted; otherwise include a reproducible collection recipe and source manifest.
- `evaluation/` — 60 word pairs and the speaker's neighbour-list judgements.

Do not invent speaker judgements. Record who performed the language evaluation in a privacy-respecting way and distinguish their assessments from your own.
