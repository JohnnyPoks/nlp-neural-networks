# Project 4A — Routing a Farmer's Question

## Problem and approach
The task is to route short farmer questions to an appropriate topic. Two experiments compare TF-IDF + Logistic Regression with a PyTorch feed-forward network (128 hidden units, ReLU). Experiment A uses the five local routing categories; Experiment B is a separate public-data crop classification task.

## Experiment A — constructed local SMS questions
The notebook generated 500 constructed SMS-style questions, 100 per category: pest/disease, planting/seed, soil/fertiliser, market/price and other/unclear. Wording includes English, French, Pidgin-style expressions and code-switching. The data contains 444 unique strings and was split 70/15/15 (350/75/75).

### Results
- Logistic Regression: validation macro F1 **1.0000**; test macro F1 **1.0000**.
- The FFN used dropout 0.3 and was trained for 20 epochs. The learning-rate experiment gave:

| Learning rate | Best validation macro F1 | Best epoch | Final validation loss |
|---:|---:|---:|---:|
| 0.1 | 1.0000 | 2 | 0.0128 |
| 0.01 | 1.0000 | 1 | 0.0003 |
| 0.001 | 1.0000 | 4 | 0.0380 |
| 0.0001 | 0.8740 | 20 | 1.4497 |

The selected FFN (learning rate 0.1) achieved test macro F1 **1.0000**. Both models classified all 75 test items correctly.

### Interpretation and limits
The perfect scores are not evidence of real-world routing ability. The data was generated from a small set of seed phrasings with randomized greetings and context. Closely related variants can appear in both training and test splits, making the task much easier than routing genuinely new farmer messages. The extra neural-network complexity did not improve the measured score over Logistic Regression.

## Experiment B — public FarmerChat crop classification
The initial Kenya configuration of `DigiGreen/farmerchat-queries-v2` was unsuitable for multi-class crop classification: all 6,815 rows were labelled `generic`. The notebook was corrected to use the larger [Digital Green FarmerChat Agricultural Q&A Dataset](https://huggingface.co/datasets/DigiGreen/farmerchat-queries-large), streamed from the Hub. It filters to crop assets and uses the dataset's original `asset_name` as the label, without mapping labels to the five local categories.

The executed run scanned 7,073 rows and retained 1,238 unique questions across eight original crop labels:

| Crop label | Questions |
|---|---:|
| Corn (maize) | 238 |
| Potato | 173 |
| Coffee | 170 |
| Cabbage | 167 |
| Rice | 150 |
| Onion | 136 |
| Beans | 106 |
| Avocado | 98 |
| **Total** | **1,238** |

### Results
The stratified split produced 866 training, 186 validation and 186 test questions.

| Model | Test macro F1 |
|---|---:|
| TF-IDF + Logistic Regression | **0.9945** |
| TF-IDF + PyTorch FFN (learning rate 0.001) | **0.9582** |

The FFN per-class F1 scores were: avocado 0.96, beans 0.90, cabbage 0.96, coffee 0.98, corn 0.97, onion 0.92, potato 0.96 and rice 1.00. Logistic Regression performed better on this sample. The confusion matrix and detailed classification report are included in the notebook.

## Three failure cases and explanations

**Observed-error limitation:** both models classified all 75 Experiment A test items correctly, and the public Experiment B Logistic Regression achieved macro F1 0.9945. The saved report does not list raw misclassified FarmerChat questions. The following therefore distinguish measured weaknesses from stress cases rather than inventing wrong predictions:

1. **Unseen crop name or spelling:** a question about a crop spelling or local name absent from the training split may be assigned to one of the eight known crop labels incorrectly. The model uses learned word features and has no explicit synonym or local crop-name dictionary. This is a plausible boundary case, not a quoted observed error.
2. **Question about a non-crop topic:** a question about irrigation equipment, a loan or a market problem may not fit any crop class. Experiment B filters to crop assets and has no `other` class, so an out-of-scope question must still be forced into one of the crop labels.
3. **Near-duplicate template in Experiment A:** a lightly reworded version of a generated SMS may be classified correctly because similar seed phrasing occurs in training. The perfect test scores and 444 unique strings from 500 generated messages indicate that the random split may not test genuinely new farmer language. This is a dataset/evaluation failure rather than a recorded wrong prediction.

A strict three-misclassification analysis requires retaining and reviewing the raw rows where predictions differ from labels on a more representative test set. No such examples are claimed in this report.

## Overall conclusion
For the constructed local task, both models achieved perfect results, but the synthetic templates make this an optimistic test. On the public crop-label task, Logistic Regression outperformed the FFN. Neither experiment establishes that a system is ready to route real Cameroonian farmer SMS. A genuine local dataset with independent labels and representative unseen messages is needed before deployment.

## Limitations and provenance
Experiment A is generated coursework data, not messages collected from farmers; no participant consent or human annotation is claimed. Experiment B is English FarmerChat data from multiple countries, not a Cameroonian corpus. Its questions and crop labels are used as supplied. The two experiments have different tasks and label sets, so their scores should not be compared as if they measured the same problem. No independent inter-annotator agreement is claimed.

## Sources
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-v2
- https://huggingface.co/datasets/DigiGreen/farmerchat-queries-large
