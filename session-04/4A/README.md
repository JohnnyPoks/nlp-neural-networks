# Project 4A — Farmer SMS Routing

Two experiments:
- A: 500 constructed short SMS questions across the five handbook categories, with English, French, Cameroonian Pidgin-style wording and code-switching.
- B: public Digital Green FarmerChat Kenya questions, retaining the dataset's original crop labels.

Both experiments compare TF-IDF + Logistic Regression and a PyTorch feed-forward network. Experiment A also tests learning rates 0.1, 0.01, 0.001 and 0.0001.

Run the notebook in Google Colab. Dependencies and public dataset loading are handled in the notebook.

Limitations: Experiment A is constructed, not collected. Experiment B is English-language Kenyan data; its query text is rephrased in the dataset and uses crop labels, not the five local routing categories. The two tasks are not directly comparable.

Source: https://huggingface.co/datasets/DigiGreen/farmerchat-queries-v2
