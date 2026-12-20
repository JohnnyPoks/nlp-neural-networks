# Project 4B — An Archive Nobody Can Search

## Purpose
Evaluate feed-forward neural networks for topic classification and observe how dropout changes training and validation loss.

## Experiment A — constructed broadcast-style data
The notebook constructs 600 segments across six topics: health, agriculture, local politics, music and entertainment, religious programming, and public announcements. It includes varied lengths and English, French and Pidgin-style wording. These are constructed examples, not verbatim transcripts or collected station material. They are expanded from a limited set of seed segments with varied programme context, so repeated wording may still make the task easier than a real archive. The split is 70/15/15.

### Results
Complete after Colab execution. Include baseline test macro F1, per-category F1, the three dropout settings, training/validation loss curves, selected neural model test macro F1 and confusion matrix.

### Station verdict
Write a short verdict based on the measured per-category results. Do not claim a real station archive is ready based only on constructed text.

## Experiment B — public MasakhaNEWS adaptation
Dataset: [MasakhaNEWS](https://huggingface.co/datasets/masakhane/masakhanews). The notebook combines English, French and Nigerian Pidgin subsets and retains the seven original topic labels: business, entertainment, health, politics, religion, sports and technology. It uses supplied train, validation and test splits.

Complete after execution with baseline and neural results, dropout comparison, per-category F1 and confusion matrix. The notebook also exports a 100-item annotation template with separate columns for two annotators. Have both annotators label the same items independently, then calculate and report agreement; do not treat the constructed labels as independent annotations.

## Limitations
- Experiment A is constructed and does not satisfy the use of genuine transcripts or published programme material.
- Experiment B contains African news articles, not Cameroonian radio programme logs. It has seven original labels rather than the six local radio topics.
- Nigerian Pidgin is not Cameroonian Pidgin.
- Independent annotation of 100 segments and inter-annotator agreement have not been completed.
- Scores from the two tasks are not directly comparable.

## Sources
- https://huggingface.co/datasets/masakhane/masakhanews
- https://huggingface.co/datasets/masakhane/masakhanews/blob/main/README.md
