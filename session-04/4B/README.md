# Project 4B — Community Radio Archive

Two experiments:
- A: 600 constructed broadcast-style segments across six local radio topics.
- B: MasakhaNEWS English, French and Nigerian Pidgin articles, preserving the seven original topic labels.

Both compare TF-IDF + Logistic Regression with a PyTorch feed-forward network. Dropout settings 0.0, 0.3 and 0.6 are compared over 20 epochs.

Run in Google Colab. Dependencies and public dataset loading are handled in the notebook.

Limitations: Experiment A is constructed text, not transcripts. Experiment B is human-annotated African news, not Cameroonian radio logs. It includes Nigerian Pidgin, not Cameroonian Pidgin. The two label schemes differ.
