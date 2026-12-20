# Project 5A — Word Vectors for Cameroonian Pidgin

## Problem and objective

## Corpus and provenance

| Source | Sentences | Collection/access method | Notes/permissions |
|---|---:|---|---|

Total sentences: **[to be measured; target at least 5,000]**.

## Orthographic normalisation

Describe the convention and include a mapping table of frequent spelling variants.

| Observed variant | Normalised form | Reason |
|---|---|---|

## Models and settings

| Model | Architecture/settings | Vocabulary size |
|---|---|---:|
| Word2Vec | Skip-gram, 100 dimensions, window 5 | |
| FastText | Same corpus; document all settings | |
| English GloVe | State exact pretrained vectors/version | |

## Evaluation results

### Similarity pairs (30 similar, 30 unrelated)

Describe how the fluent speaker selected/judged pairs and report the separation metric and results.

### Nearest-neighbour judgement

| Query word | Word2Vec neighbours | Speaker judgement | FastText neighbours | Speaker judgement |
|---|---|---|---|---|

### English GloVe comparison

Report coverage and a numeric mismatch/comparison method.

## t-SNE visualisation

Describe the top-300-word plot and only name clusters supported by inspection and speaker knowledge.

## Three failure cases

Record three actual word/vector failures, the relevant input or query, observed output, and why it failed. Do not invent speaker judgements.

## Discussion, limitations and conclusion

## Sources and project files
