# Project 1A — Does This Model Work Here?

## 1. Purpose

This project tests whether ready-made sentiment-analysis models can correctly classify Cameroonian French, English and Pidgin/code-switched text. The models were evaluated on the same dataset so their results could be compared across the three language groups.

No model was trained.

## 2. Dataset

The dataset contains **155 public text entries**:

| Language group | Entries | Source |
|---|---:|---|
| French | 40 | Glotelho Google Play reviews |
| English | 40 | Glotelho Google Play reviews |
| Pidgin/code-switched | 75 | Public comments from the WALLANG.237 YouTube channel |
| **Total** | **155** | |

The French and English entries are reviews of an e-commerce app. The Pidgin/code-switched entries are audience comments on news videos. Facebook and TikTok searches did not provide a practical source of Pidgin comments, so YouTube comments were used. These comments are not product reviews, which means the source and subject matter are not identical across the three groups.

The CSV contains working sentiment labels (positive, negative or neutral). These labels were used as reference labels during evaluation, but they were not independently validated by two human annotators. The scores therefore measure agreement with the working labels, not verified ground truth.

**Dataset:** [project_1a_reviews.csv](project_1a_reviews.csv)

## 3. Models tested

Both models were run on the same 155 entries.

### Model 1 — DistilBERT English baseline

- Model: distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Hugging Face task: sentiment-analysis
- Output labels: negative and positive.
- It does not have a neutral class.

### Model 2 — Horizon multilingual sentiment

- Model: Horizon-Labs/multilingual-sentiment-small
- Hugging Face task: text-classification
- Output labels observed in the run: negative, neutral and positive.

The comparison used the same text entries and the same working reference labels for both models. Macro F1 was calculated over all three sentiment classes, including classes a model did not predict.

## 4. Results

| Language group | Entries | DistilBERT accuracy | DistilBERT macro F1 | Horizon accuracy | Horizon macro F1 |
|---|---:|---:|---:|---:|---:|
| French | 40 | 52.50% | 0.387 | 80.00% | 0.779 |
| English | 40 | 87.50% | 0.577 | 80.00% | 0.599 |
| Pidgin/code-switched | 75 | 58.67% | 0.429 | 64.00% | 0.577 |

Horizon had higher accuracy on the French and Pidgin/code-switched groups. DistilBERT had higher accuracy on the English group. Horizon's macro F1 was higher in all three groups.

DistilBERT made **55 incorrect predictions out of 155**. It predicted only positive and negative, so every neutral reference entry was counted as incorrect.

Horizon made **43 incorrect predictions out of 155**. It produced all three sentiment labels, including neutral.

## 5. Examples of incorrect predictions

The examples below are taken from the notebook's saved prediction outputs. Confidence is the score returned by the model for its predicted label.

| Model | Group | Text (shortened where needed) | Reference | Prediction | Confidence |
|---|---|---|---|---|---:|
| DistilBERT | French | “Bonne application e-com Je comprends pas comment les gens font pour pas aimer 5⭐ mériter” | Positive | Negative | 94.37% |
| DistilBERT | English | “The application is great for shopping, fast …” | Positive | Negative | 99.38% |
| DistilBERT | Pidgin/code-switched | “Asweh di Yango app na better thing. Make government juh bring the thing back ya” | Positive | Negative | 99.82% |
| Horizon | Pidgin/code-switched | “Good evening onku di man More grace” | Neutral | Positive | 85.38% |
| Horizon | Pidgin/code-switched | “A di wait you oooh” | Neutral | Positive | 52.53% |

The examples show that a high confidence score does not guarantee that a prediction matches the reference label. Short greetings, expressions of appreciation and messages whose sentiment depends on context can also be difficult to classify.

## 6. Limitations

- **Dataset size:** 155 entries is a small sample and may not represent all customers or the full range of Cameroonian language use.
- **Different source contexts:** French and English texts are e-commerce app reviews, while the Pidgin/code-switched texts are comments on news videos. The subject matter and reasons for commenting differ.
- **Reference labels:** the working labels were not independently checked by two human annotators, so the evaluation scores have this limitation.
- **Language coverage:** the baseline is English-only and binary. Its lack of a neutral class affects its results, especially when evaluated against three reference labels.
- **Code-switching:** the Pidgin group includes mixed-language expressions, informal spelling, greetings and reactions. Some comments are not directly about a product or service.
- **Model confidence:** both models can return confident predictions that do not match the working reference label.

## 7. Project files

- [Notebook — model runs and evaluation](notebook.ipynb)
- [Dataset — 155 collected entries and working labels](project_1a_reviews.csv)
- [Review collection script](collect_reviews.py)
- [Project README](README.md)

The notebook contains the model outputs, per-language metrics and the incorrect-prediction comparison.

## Failure-case explanations

The examples in the error table are observed incorrect predictions from the saved run:

1. **French positive review classified as negative by DistilBERT:** the text contains informal phrasing and a positive star-rating cue. The English-only model does not reliably interpret the French wording, and its binary output cannot represent neutral sentiment.
2. **English positive review classified as negative by DistilBERT:** even in English, the model can misread review-specific phrasing or context. This shows that English coverage does not guarantee correct interpretation of every short review.
3. **Pidgin/code-switched positive comment classified as negative by DistilBERT:** the expression “na better thing” is a positive local construction, but the model's English-centric vocabulary and learned sentiment associations do not capture it reliably.

The two Horizon examples in the table add another observed pattern: greetings or appreciation can be predicted as positive even when the working reference label is neutral. These are errors against the available labels, which have not been independently validated.

