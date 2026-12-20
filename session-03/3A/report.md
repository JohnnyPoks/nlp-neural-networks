# Project 3A — Mobile Money Complaint Triage

## Purpose

This project compares simple text-classification baselines for routing financial complaints. It contains two separate experiments: a synthetic six-category Cameroonian mobile-money task following the handbook, and a public complaints task using the dataset's own labels.

## Dataset A: synthetic mobile-money messages

The notebook generated 600 synthetic/reconstructed messages, with 100 examples in each of the six handbook categories: failed transfer, wrong number, agent misconduct, PIN/account access, network/service outage and general enquiry. These are not real customer complaints. The current messages use repeated templates and recurring wording. Although a few greetings or expressions such as “Bonjour” and “Abeg” appear, the message bodies remain predominantly English; this is not a genuine multilingual or code-switched dataset. The repeated class-specific wording makes the task unusually easy and creates a risk of template leakage. The experiment is retained as a simple synthetic baseline rather than rebuilt, because a new synthetic rewrite would still not replace real, independently annotated complaints.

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

The public dataset contains 6,469 training records and 1,635 supplied test records across seven product categories. A 15% stratified validation split was taken from the supplied training partition.

Validation results:

| Model | Validation macro F1 |
|---|---:|
| BoW + Naive Bayes | 0.7829 |
| BoW + Logistic Regression | 0.8209 |
| TF-IDF + Naive Bayes | 0.7527 |
| TF-IDF + Logistic Regression | **0.8379** |

Selected model: TF-IDF + Logistic Regression.

Test results:

| Category | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Bank account | 0.72 | 0.79 | 0.75 | 240 |
| Credit card | 0.83 | 0.80 | 0.82 | 219 |
| Credit reporting | 0.81 | 0.88 | 0.85 | 216 |
| Debt collection | 0.86 | 0.81 | 0.84 | 240 |
| Money transfer | 0.77 | 0.74 | 0.75 | 240 |
| Mortgage | 0.93 | 0.89 | 0.91 | 240 |
| Student loan | 0.94 | 0.95 | 0.94 | 240 |
| **Macro average** | **0.84** | **0.84** | **0.84** | **1,635** |

Overall accuracy was 0.84. The largest confusion was between bank-account and money-transfer complaints: 34 bank-account cases were predicted as money transfer, and 46 money-transfer cases were predicted as bank account. This is understandable because both categories contain overlapping language about funds, accounts, transactions and transfers.

## Error analysis and features

For Dataset A, the confusion matrix contains no test errors, so there is no most-confused pair in this split. This is itself a warning: the synthetic examples are too separable to provide a realistic error analysis. Its strongest features include generic repeated wording such as “the”, “morning”, “please” and greetings, alongside category terms. These are signs that the classifier can learn the templates and repeated phrasing.

For Dataset B, the largest confusion is between bank-account and money-transfer complaints (80 errors in both directions combined). The top features are mostly meaningful product terms and provider names, for example “checking”, “deposit”, “paypal”, “venmo”, “mortgage”, “mohela” and “student loan”. Some provider names and dataset-specific wording may not generalise to other countries or institutions.

## Three failure cases and explanations

**Important evidence limitation:** Dataset A's selected model classified all 90 synthetic test messages correctly, so there are no observed test misclassifications to quote. The following are concrete failure-boundary examples from the task design, not claims that the saved test run got these exact messages wrong. Dataset B's saved report records 80 confusions between bank-account and money-transfer labels, but the notebook report does not preserve the corresponding raw complaint texts here.

1. **Overlapping account/transfer complaint:** a complaint describing money leaving an account but not reaching a recipient can fit both `bank_account` and `money_transfer`. The public experiment's largest confusion pair is exactly these two labels (34 bank-account cases predicted as money transfer; 46 money-transfer cases predicted as bank account). Shared terms about funds, accounts and transfers make the product boundary difficult.
2. **Provider-specific wording:** a complaint containing a provider name such as “PayPal” or “Venmo” may be classified using that name rather than the underlying issue. The top-feature inspection shows provider names among influential features; this can fail when a new provider or local Cameroonian service appears.
3. **Template wording in the synthetic set:** repeated phrases such as “please” and “morning” occur across generated examples. A model may rely on these recurring templates rather than the actual complaint intent. The perfect synthetic test score and generic top features indicate this risk, although no specific synthetic test error was observed.

To meet the handbook's strict requirement fully, future evaluation needs raw, independently labelled misclassified complaints from a representative local dataset. Do not present the design examples above as observed wrong predictions.

## Annotation and limitations

Independent double annotation of 100 messages and inter-annotator agreement have not been completed. The synthetic labels were assigned during generation and are not independent human annotations.

The public dataset is a US financial complaints dataset. It is not representative of Cameroonian mobile-money users, languages or support channels. Its seven product labels are different from the six complaint-issue labels in the synthetic experiment. Therefore, macro F1 scores from the two experiments are not directly comparable as if they were the same classification task.

## Conclusion

The synthetic experiment fulfils the six-category baseline structure but exposes how template-generated text can produce misleadingly perfect scores. The public-data experiment adds a check using real complaint narratives and the original dataset labels. Neither experiment alone demonstrates that a model is ready to route real Cameroonian mobile-money complaints. More representative local data and independent human annotation are needed.

## Sources and project files

- [CFPB Complaints Mini dataset](https://huggingface.co/datasets/liri-uzh/cfpb-complaints-mini)
- [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/)
- [Notebook](notebook.ipynb)
