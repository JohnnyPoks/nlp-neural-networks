# Project 4A — Farmer SMS Routing

Two experiments:
- A: 500 constructed short SMS questions across the five handbook categories, with English, French, Cameroonian Pidgin-style wording and code-switching.
- B: public Digital Green FarmerChat questions, using original crop-specific `asset_name` labels from the large release.

Both experiments compare TF-IDF + Logistic Regression and a PyTorch feed-forward network. Experiment A also tests learning rates 0.1, 0.01, 0.001 and 0.0001.

Run the notebook in Google Colab. Dependencies are installed in the notebook. Experiment B streams the public dataset and caps the number of examples per crop label to keep memory use manageable.

Limitations: Experiment A is constructed, not collected, and its perfect scores are likely affected by repeated seed patterns. Experiment B contains English farmer questions from a multi-country dataset, not Cameroonian messages; its original crop labels are not mapped to the five local categories. The two tasks are not directly comparable.

Sources:
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-large
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-v2 (initial Kenya subset was single-class: all crop labels were `generic`)
