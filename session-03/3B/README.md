# Project 3B — Spotting a Scam Job Advert

## Aim
Train a TF-IDF + Logistic Regression baseline with bigrams to distinguish genuine and suspected fraudulent job adverts. Evaluate precision and recall across thresholds, choose an operating point, and report false positives.

## Dataset
The notebook uses the public EMSCAD / Fake Job Posting dataset mirrored at [Hugging Face](https://huggingface.co/datasets/haoxianc/shivamb_real-or-fake-fake-jobposting-prediction). It contains 17,880 international job postings, including 866 labelled fraudulent postings. The notebook samples 200 from each class.

This dataset is not specific to Cameroon and was collected in 2012–2014. It is a practical public-data adaptation, not a current sample of Cameroonian WhatsApp/Facebook adverts.

## Run
Open `notebook.ipynb` in Google Colab and run all cells. Dependencies are installed in the notebook.

## Important limitation
The source provides existing labels. It does not satisfy the handbook's independent second-person annotation of 80 adverts. Report this limitation; do not invent agreement scores.

## Safety
Use the classifier only to flag adverts for human review. Do not automatically block adverts, accuse posters, or publish lists of flagged adverts.
