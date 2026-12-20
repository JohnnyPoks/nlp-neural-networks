# Project 3A — Mobile Money Complaint Triage

## Aim
Compare four bag-of-words and TF-IDF baselines in two separate complaint-text experiments.

## Experiments

**A. Synthetic Cameroonian mobile-money messages**
- 600 generated messages, 100 in each of the six handbook categories.
- 70/15/15 split.
- These are synthetic/reconstructed examples, not real customer complaints. A few greetings such as “Bonjour” and “Abeg” appear, but the message bodies are still predominantly English; this is not genuine multilingual/code-switched coverage. Repeated templates cause leakage and overly high scores. The experiment is retained as a synthetic baseline, not rebuilt.

**B. Public consumer complaints**
- Dataset: [CFPB Complaints Mini](https://huggingface.co/datasets/liri-uzh/cfpb-complaints-mini).
- Uses real English-language complaint narratives and the dataset's seven existing product labels.
- No translation or synthetic relabelling.
- The labels describe US financial products, not the six Cameroonian mobile-money complaint issues. Treat this as a separate comparison experiment, not a direct replacement for the handbook task.

## Run
Open `notebook.ipynb` in Google Colab and run all cells. Dependencies are installed in the notebook. The public dataset is downloaded through Hugging Face Datasets.

## Models
- BoW + Naive Bayes
- BoW + Logistic Regression
- TF-IDF + Naive Bayes
- TF-IDF + Logistic Regression

## Important limitations
- The synthetic experiment achieved perfect scores, likely because of repeated templates and category-specific wording. Do not present this as evidence of real-world readiness.
- The public-data experiment selected TF-IDF + Logistic Regression (validation macro F1 0.8379) and achieved test macro F1 0.84. Its product labels and US source make it a separate task, not a substitute for local mobile-money complaints.
- The public dataset is US-based and English-language; it is not a representative sample of Cameroonian mobile-money complaints.
- Independent double annotation of 100 examples has not been completed. Do not report inter-annotator agreement.
