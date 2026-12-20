# Project 3A — Mobile Money Complaint Triage

## Purpose

This project compares simple text-classification baselines for routing financial complaints. It contains two separate experiments: a synthetic six-category Cameroonian mobile-money task following the handbook, and a public complaints task using the dataset's own labels.

## Dataset A: synthetic mobile-money messages

The notebook generated 600 synthetic/reconstructed messages, with 100 examples in each of the six handbook categories: failed transfer, wrong number, agent misconduct, PIN/account access, network/service outage and general enquiry. These are not real customer complaints. The current messages use repeated templates and recurring wording, which makes the task unusually easy and creates a risk of template leakage.

The data was split 70/15/15: 420 training, 90 validation and 90 test messages.

## Dataset B: public consumer complaints

The second experiment uses [CFPB Complaints Mini](https://huggingface.co/datasets/liri-uzh/cfpb-complaints-mini), a teaching subset of the US Consumer Financial Protection Bureau's public complaint database. It contains complaint narratives and seven product labels: bank account, credit card, credit reporting, debt collection, money transfer, mortgage and student loan.

The notebook uses the dataset as provided. It does not translate messages or create new labels. The supplied training partition is divided into training and validation sets; the supplied test partition is kept for final evaluation. This is real complaint text, but it is English-language US consumer-finance data, not Cameroonian mobile-money support messages. Its labels describe financial products rather than the six complaint issues in Dataset A.

## Method

Both experiments compare:
- Bag-of-words + Naive Bayes
- Bag-of-words + Logistic Regression
- TF-IDF + Naive Bayes
- TF-IDF + Logistic Regression

Unigrams and bigrams are used. Models are selected using validation macro F1, then the selected model is evaluated on the relevant test set. The notebook also displays confusion matrices and the top 15 features per class.

## Results — Dataset A

| Model | Validation macro F1 |
|---|---:|
| BoW + Naive Bayes | 1.000 |
| BoW + Logistic Regression | 1.000 |
| TF-IDF + Naive Bayes | 1.000 |
| TF-IDF + Logistic Regression | 1.000 |

Selected model: BoW + Naive Bayes (first model in the tied ranking).

Test macro F1: 1.000. Precision, recall and F1 were 1.00 for all six categories; all 90 test examples were classified correctly.

These perfect results should not be interpreted as evidence of real-world performance. The generated messages contain repeated structures and class-specific wording. The model can learn the templates rather than robust complaint patterns.

## Results — Dataset B

Run the updated notebook in Colab and record the four validation macro F1 scores, selected model, test classification report and confusion matrix here. These results have not yet been generated in the current notebook version.

## Error analysis and features

For Dataset A, the confusion matrix contains no test errors, so there is no most-confused pair in this split. This is itself a warning: the synthetic examples are too separable to provide a realistic error analysis. The top features also contain generic repeated wording such as greetings and time expressions, alongside category terms. This suggests that some features reflect template construction rather than only genuine complaint signals.

For Dataset B, use the confusion matrix and top-feature output from the updated notebook to identify the most-confused pair and inspect whether features reflect product categories or dataset-specific wording.

## Annotation and limitations

Independent double annotation of 100 messages and inter-annotator agreement have not been completed. The synthetic labels were assigned during generation and are not independent human annotations.

The public dataset is a US financial complaints dataset. It is not representative of Cameroonian mobile-money users, languages or support channels. Its seven product labels are different from the six complaint-issue labels in the synthetic experiment. Therefore, macro F1 scores from the two experiments are not directly comparable as if they were the same classification task.

## Conclusion

The synthetic experiment fulfils the six-category baseline structure but exposes how template-generated text can produce misleadingly perfect scores. The public-data experiment adds a check using real complaint narratives and the original dataset labels. Neither experiment alone demonstrates that a model is ready to route real Cameroonian mobile-money complaints. More representative local data and independent human annotation are needed.

## Sources and project files

- [CFPB Complaints Mini dataset](https://huggingface.co/datasets/liri-uzh/cfpb-complaints-mini)
- [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/)
- [Notebook](notebook.ipynb)
