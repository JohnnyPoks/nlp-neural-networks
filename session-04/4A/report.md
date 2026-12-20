# Project 4A — Routing a Farmer's Question

## Purpose
Compare TF-IDF + Logistic Regression with a PyTorch feed-forward network for short farmer questions.

## Experiment A — constructed local SMS data
The notebook constructs 500 short questions across the five handbook categories: pest and disease, planting and seed, soil and fertiliser, market and price, and other or unclear. English, French, Cameroonian Pidgin-style wording and code-switching are represented. These are constructed examples, not collected farmer messages. They are generated from a small set of seed phrasings with randomized context, greetings and informal variants. The data is split 70/15/15.

### Results
- Dataset: 500 messages, 444 unique text strings; 100 examples per class.
- Test set: 75 messages (15 per class).
- TF-IDF + Logistic Regression: validation macro F1 **1.0000**; test macro F1 **1.0000**.
- FFN learning-rate experiment:

| Learning rate | Best validation macro F1 | Best epoch | Final validation loss |
|---:|---:|---:|---:|
| 0.1 | 1.0000 | 2 | 0.0128 |
| 0.01 | 1.0000 | 1 | 0.0003 |
| 0.001 | 1.0000 | 4 | 0.0380 |
| 0.0001 | 0.8740 | 20 | 1.4497 |

The selected FFN used learning rate **0.1** and achieved test macro F1 **1.0000**. Both models classified all 75 test examples correctly.

### Interpretation
The perfect scores should not be treated as evidence of real-world farmer-message performance. The dataset is synthetic, generated from a small set of seed phrasings, and contains recurring category-specific wording. Random splitting can place closely related template variants in both training and test sets, making the task much easier than routing unseen farmer messages. The results mainly show that both models can learn this constructed dataset; they do not establish readiness for deployment. A larger collection of genuine, independently labelled farmer questions is needed for a meaningful field evaluation.

## Experiment B — public FarmerChat adaptation
The first public selection, the Kenya configuration of `DigiGreen/farmerchat-queries-v2`, could not support multi-class crop classification: the executed notebook found **6,815 rows all labelled `generic`**. The dataset card defines `generic` as a query with no specific crop. This was a dataset-label limitation, not a model-training error.

The notebook has therefore been corrected to use [Digital Green FarmerChat Agricultural Q&A Dataset (Large)](https://huggingface.co/datasets/DigiGreen/farmerchat-queries-large). It streams the dataset rather than loading the full 1.4-million-row release into memory, filters records whose original `asset_type` is `crop`, and uses the original crop-specific `asset_name` as the class label. It selects up to eight sufficiently represented labels and caps examples per label to keep the TF-IDF and FFN experiment manageable. No labels are remapped to the five local categories.

### Results
Run the corrected Experiment B cells in Colab and insert the retained class counts, test macro F1 for both models, per-class scores and confusion matrix here. These results are not available yet.

## Limitations
- Experiment A is constructed and does not replace genuine farmer SMS; its perfect scores are likely inflated by repeated seed patterns across the random split.
- Experiment B uses English FarmerChat questions from a multi-country dataset, not Cameroonian farmer messages. The crop labels are the dataset's original asset names.
- The first v2 Kenya selection was single-class (`generic`) and has been replaced; do not report it as a successful classification experiment.
- No independent human annotation or inter-annotator agreement is claimed.
- Scores from Experiments A and B are not directly comparable because they use different datasets and label sets.

## Sources
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-v2
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-large
