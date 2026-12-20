# Project 3A — Mobile Money Complaint Triage

## Aim
Compare four bag-of-words and TF-IDF baselines for routing messages into six mobile-money complaint categories.

## Dataset approach
No suitable public dataset was found that provides 600 Cameroonian mobile-money complaint messages labelled with the handbook's six categories. The notebook therefore creates 600 clearly labelled synthetic/reconstructed examples (100 per category). This is a practical coursework fallback, not real customer data.

## Run
Open `notebook.ipynb` in Google Colab and run all cells. Dependencies are installed in the notebook.

## Important limitation
The handbook asks for 100 messages to be labelled independently by two people. Template-generated labels do not meet that requirement; no inter-annotator agreement can be reported. The results must be presented as a synthetic-data baseline, with template leakage discussed.

## Categories
- Failed transfer
- Sent to wrong number
- Agent misconduct
- PIN or account access
- Network or service outage
- General enquiry
