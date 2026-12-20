# Project 4B — Community Radio Archive Classification

## Problem and approach
The project investigates whether short broadcast-style text can be classified by topic. Two experiments compare TF-IDF + Logistic Regression with a PyTorch feed-forward network. The neural model uses 128 hidden units and ReLU. Experiment A uses six locally chosen radio topics; Experiment B retains the public dataset's own topic labels.

## Experiment A — constructed broadcast-style segments
The notebook generated 600 constructed segments, 100 per local topic: health, agriculture, local politics, music/entertainment, public announcements and religion. The examples include English, French and Pidgin-style wording. There are 523 unique strings. The split is 70/15/15 (420/90/90).

### Results
- TF-IDF + Logistic Regression test macro F1: **1.0000**.
- The FFN was tested with dropout 0.0, 0.3 and 0.6. All three settings reached validation macro F1 **1.0000**.

| Dropout | Best validation macro F1 | Final training loss | Final validation loss | Best epoch |
|---:|---:|---:|---:|---:|
| 0.0 | 1.0000 | 0.0118 | 0.0167 | 2 |
| 0.3 | 1.0000 | 0.0162 | 0.0172 | 2 |
| 0.6 | 1.0000 | 0.0303 | 0.0221 | 2 |

The selected FFN (dropout 0.0) achieved test macro F1 **1.0000**. Both models classified all 90 test items correctly.

### Interpretation and station verdict
These results do not establish that a real community-radio archive is ready for automatic search. The examples were constructed from a limited set of seed segments with varied context and wording. Similar template patterns can occur across the random split, so the perfect score is likely optimistic. The station should not rely on this model to index its archive until it has been evaluated on genuine programme descriptions or transcripts.

## Experiment B — public MasakhaNEWS adaptation
The notebook uses the MasakhaNEWS English, French and Nigerian Pidgin (`pcm`) configurations and preserves the dataset's original topic labels. It combines the supplied train, validation and test splits while retaining each split. This is African news text, not Cameroonian community-radio transcripts; Nigerian Pidgin is not Cameroonian Pidgin.

The executed dataset contained **8,344 articles**:

| Language | Train | Validation | Test | Total |
|---|---:|---:|---:|---:|
| English | 3,309 | 472 | 947 | 4,728 |
| French | 1,474 | 211 | 420 | 2,105 |
| Nigerian Pidgin | 1,058 | 152 | 301 | 1,511 |
| **Total** | **5,841** | **835** | **1,668** | **8,344** |

The filtered data contains six original topic labels:

| Topic | Articles |
|---|---:|
| Business | 1,393 |
| Entertainment | 1,210 |
| Health | 1,402 |
| Politics | 1,626 |
| Sports | 1,991 |
| Technology | 722 |
| **Total** | **8,344** |

Religion was not present in the filtered subset used in this run, so the public experiment has six labels, not seven.

### Results
The public experiment used the supplied train/validation/test partitions.

| Model | Test macro F1 |
|---|---:|
| TF-IDF + Logistic Regression | **0.8896** |
| TF-IDF + PyTorch FFN (dropout 0.6) | **0.9002** |

The FFN per-class test F1 scores were: business 0.83, entertainment 0.92, health 0.94, politics 0.89, sports 0.97 and technology 0.85. Sports was strongest and business was weakest. The FFN's validation macro F1 increased slightly across dropout settings (0.8934, 0.8946 and 0.8947 for dropout 0.0, 0.3 and 0.6). The final training loss rose as dropout increased, while validation loss remained close (0.3168, 0.3163 and 0.3252). This suggests regularisation narrowed the training/validation gap, although the validation-score differences were small. The notebook contains the confusion matrix and full classification report.

## Three failure cases and explanations

The saved report includes per-class F1 but does not include the raw texts of individual misclassified articles. The following cases describe the observed weak categories and the input conditions that can produce errors; they are not fabricated quotations:

1. **Business article (FFN F1 0.83):** business was the weakest category. Articles mixing company results with politics, technology or market policy can contain vocabulary associated with several topics, making a single-label decision difficult.
2. **Technology article (FFN F1 0.85):** technology was the second-weakest category. A story about a technology company, digital payments or telecom regulation may also resemble business or politics because the subject areas overlap.
3. **Short or mixed-topic broadcast segment:** a short programme description may mention health and agriculture, or politics and public announcements, without enough context to identify one dominant topic. The classifier must choose one of the six labels even when the segment is genuinely multi-topic. The public dataset contains news articles rather than radio transcripts, so this kind of radio-specific input is not represented directly in the evaluation.

These explanations are consistent with the measured category weaknesses and the domain mismatch, but the notebook's saved report does not retain three raw misclassified texts. To satisfy the handbook's strict “real inputs” wording fully, the prediction-error rows should be exported and reviewed in a later audit.

## Overall conclusion
The constructed local experiment produced perfect scores but is too template-driven to support claims about real radio archives. On MasakhaNEWS, the FFN modestly outperformed Logistic Regression on test macro F1 (0.9002 versus 0.8896), with business and technology remaining weaker categories. The public result supports the feasibility of topic classification on this news dataset, not the readiness of a Cameroonian station's archive.

## Limitations, annotation and provenance
Experiment A consists of constructed text, not recordings, transcripts or published programme descriptions. Experiment B consists of human-annotated African news articles, not local radio logs. Its language mix includes Nigerian Pidgin. The 100-item annotation template was generated, but both independent annotator columns remain blank in the saved notebook output. Therefore inter-annotator agreement has **not** been measured, and this requirement remains outstanding. No consent or contributor count is claimed for the constructed data or the public dataset. The two experiments use different tasks and label sets and their scores are not directly comparable.

## Sources
- https://huggingface.co/datasets/masakhane/masakhanews
- https://huggingface.co/datasets/masakhane/masakhanews/blob/main/README.md
