# Project 3B — Spotting a Scam Job Advert

## Purpose

The aim is to help an NGO identify suspicious job adverts for human review. The classifier is a screening aid only; it should not automatically block adverts or label a person a scammer.

## Dataset

The notebook uses the public EMSCAD / Fake Job Posting dataset mirrored on [Hugging Face](https://huggingface.co/datasets/haoxianc/shivamb_real-or-fake-fake-jobposting-prediction). The original dataset contains 17,880 international job postings. After removing rows without usable text and duplicate text, the notebook retained 15,879 adverts: 15,166 genuine and 713 suspected fraudulent.

A balanced sample of 400 adverts was selected: 200 genuine and 200 suspected scams. The dataset is international and dates from 2012–2014; it is not a current Cameroon-specific dataset.

## Method

The text combines the advert title, company profile, description, requirements and benefits. Text was whitespace-normalised and duplicate text removed. The model uses TF-IDF with unigrams and bigrams, followed by Logistic Regression.

The 400-ad sample was split into 280 training, 60 validation and 60 test adverts, using stratification. The model was trained on the training split. The validation split was used to compare thresholds. The test split was evaluated once using the selected threshold.

## Precision and recall by threshold

The following values are from the validation split. False positives count genuine adverts incorrectly flagged as suspected scams.

| Threshold | Scam precision | Scam recall | Genuine adverts wrongly flagged |
|---:|---:|---:|---:|
| 0.10 | 0.500 | 1.000 | 30 |
| 0.20 | 0.500 | 1.000 | 30 |
| 0.30 | 0.526 | 1.000 | 27 |
| 0.40 | 0.707 | 0.967 | 12 |
| 0.50 | 0.879 | 0.967 | 4 |
| 0.60 | 0.957 | 0.733 | 1 |
| 0.70 | 1.000 | 0.233 | 0 |
| 0.80 | 0.000 | 0.000 | 0 |
| 0.90 | 0.000 | 0.000 | 0 |

## Operating threshold and test result

The selected threshold was **0.60**. It had the highest validation precision among thresholds with scam recall of at least 0.50. At this threshold, validation precision was 0.957 and recall was 0.733.

Test results at threshold 0.60:

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Genuine | 0.64 | 1.00 | 0.78 | 30 |
| Suspected scam | 1.00 | 0.43 | 0.60 | 30 |
| **Macro average** | **0.82** | **0.72** | **0.69** | **60** |

Test accuracy was 0.72.

Confusion matrix (rows are actual classes; columns are predicted classes):

|  | Predicted genuine | Predicted suspected scam |
|---|---:|---:|
| Actual genuine | 30 | 0 |
| Actual suspected scam | 17 | 13 |

**False positives in plain language:** Of 30 genuine adverts in the test set, 0 were incorrectly flagged for review (0%). However, 17 of the 30 suspected scam adverts were missed at this threshold. A high precision result therefore comes with a substantial loss in scam recall.

## Feature and bias inspection

The strongest features associated with suspected scams included terms such as “administrative”, “assistant”, “project”, “engineering”, “oil”, “gas”, “security” and some names. Features associated with genuine adverts included “team”, “web”, “clients”, “marketing”, “business”, “brand”, “sales”, “recruitment” and “creative”.

Some terms may reflect real patterns in the adverts, but names, industries, job functions and writing style can also be dataset-specific shortcuts. For example, the model may learn associations with particular sectors or names rather than reliable signs of fraud. These features should not be treated as proof that an individual advert is fraudulent.

## Recommendation

Use the model only to prioritise adverts for a human reviewer. The threshold of 0.60 was selected to favour precision while retaining at least 50% validation recall, but the test result shows that it missed more than half of the suspected scams. Reviewers should inspect the advert, employer identity and application process independently before taking action.

## Three failure cases and explanations

The saved test output contains 17 false negatives: suspected scam adverts classified as genuine at the selected threshold of 0.60. The notebook report does not preserve the raw text of those 17 adverts, so the following are **error patterns grounded in the measured result and feature inspection**, not invented advert quotations:

1. **Low-scoring suspected scam advert:** a suspected scam whose wording resembles an ordinary recruitment notice can fall below the 0.60 threshold. This is consistent with the 17 of 30 suspected scams missed on test (recall 0.43). A high threshold reduces false positives but allows some suspicious adverts through.
2. **Advert with familiar professional vocabulary:** terms such as “engineering”, “oil” or “security” appear among features associated with suspected scams. A genuine advert in one of these sectors could be wrongly flagged if it receives a high score. The test set had zero false positives, but validation at threshold 0.60 still contained one genuine advert wrongly flagged; the feature list also signals a potential shortcut risk.
3. **New employer or unfamiliar wording:** an advert from an employer or sector not represented in the 400-ad sample may not share the learned patterns. TF-IDF cannot understand whether the employer is legitimate from text alone, and the old international dataset may not capture current Cameroonian recruitment language.

The first pattern is supported by the test false-negative count; the second is a documented validation error and feature-risk explanation; the third is a limitation-based stress case. The exact raw examples should be extracted from the notebook's prediction rows before claiming three individually quoted misclassified adverts.

## Limitations

- The dataset is international and old (2012–2014), not representative of current Cameroonian job adverts or local scam patterns.
- The balanced 400-ad sample does not reflect the original dataset prevalence (713 suspected fraudulent adverts among 15,879 retained adverts).
- The test set is small (60 adverts), so the reported metrics may vary substantially with another sample.
- The source dataset's existing labels were used. Independent second-person annotation of 80 adverts, as requested in the handbook, has not been completed.
- A classifier score is not proof of fraud. Human review remains necessary.

## Sources and project files

- [EMSCAD / Fake Job Posting dataset](https://huggingface.co/datasets/haoxianc/shivamb_real-or-fake-fake-jobposting-prediction)
- [Notebook](notebook.ipynb)
