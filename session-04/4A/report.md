# Project 4A — Routing a Farmer's Question

## Purpose
Compare TF-IDF + Logistic Regression with a PyTorch feed-forward network for short farmer questions.

## Experiment A — constructed local SMS data
The notebook constructs 500 short questions across the five handbook categories: pest and disease, planting and seed, soil and fertiliser, market and price, and other or unclear. English, French, Cameroonian Pidgin-style wording and code-switching are represented. These are constructed examples, not collected farmer messages. They are generated from a small set of seed phrasings with randomized context, greetings and informal variants, so recurring wording can still make the task easier than real farmer SMS. The data is split 70/15/15.

### Results
Complete after Colab execution. Record baseline validation and test macro F1, all four learning-rate validation scores, the selected neural model's test macro F1, loss-curve observations and the two-row test comparison.

### Interpretation
Discuss whether the neural network's extra complexity is justified on 500 short messages. Logistic Regression winning is a valid result.

## Experiment B — public FarmerChat adaptation
Dataset: [Digital Green FarmerChat](https://huggingface.co/datasets/DigiGreen/farmerchat-queries-v2), Kenya configuration. The notebook uses the dataset's question text and original crop labels. It does not remap labels to the five local categories. The dataset describes its query text as rephrased by an intent-classification model.

Complete this section after execution with class counts, baseline and neural results, confusion matrix and per-class F1.

## Limitations
- Experiment A is constructed and does not replace genuine farmer SMS.
- Experiment B contains English questions from Kenya, not Cameroon; its query text is rephrased and its crop labels define a different task.
- No independent human annotation or inter-annotator agreement is claimed.
- Scores from the two experiments are not directly comparable.

## Sources
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-v2
