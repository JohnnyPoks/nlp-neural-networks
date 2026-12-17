# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project builds a preprocessing pipeline for short Cameroonian social media comments and compares three tokenisation methods.

## Project files

- [Notebook](notebook.ipynb) — cleaning, tokenisation, vocabulary and OOV measurements.
- [Dataset](project_2a_comments.csv) — 500 comments, including the language-mix label and source basis.
- [Report](report.md) — summary of the method, measurements, failure cases and limitations.

## Dataset requirements

The project handbook asks for 400 short public comments or comments written with classmates. The notebook reserves 100 comments for the held-out set, giving 500 comments in total. Assign every comment one of these labels:

- Mostly French
- Mostly English
- Mostly Pidgin
- Mixed

Remove names, phone numbers, account details and other identifiers before adding any text to the dataset. Record whether each item is public text or written for the project. Do not describe generated or classroom-written examples as real public comments.

## Run the notebook

Open the notebook in Google Colab or Jupyter. Upload `project_2a_comments.csv` to the working directory, then run the cells from top to bottom. The first cells install the required libraries and download the French spaCy model and multilingual tokenizer.
