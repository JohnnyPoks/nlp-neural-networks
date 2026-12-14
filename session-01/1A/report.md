# Project 1A — Does this model work here?

> **Formatting for the final one-page document:** Times New Roman; black text; title 16 pt; section headings 14 pt; body 12 pt. Keep the report to one page. Replace every bracketed instruction only after the experiment has been run.

## Recommendation

[In two or three plain-language sentences, tell the e-commerce founder whether this model should be used as-is, used only with human review, or not used for these reviews. Base the recommendation on the three language-group results below.]

## What we tested

We evaluated the ready-made Hugging Face sentiment pipeline `pipeline("sentiment-analysis")` on 120 short customer-text examples from Cameroon. The dataset contained [N] French, [N] English and [N] code-switched/Pidgin examples. Data came from [source types and collection period]. [State how many contributors were involved, how consent/reuse permission was handled, and what identifying information was removed.]

The reference labels were [label process]. Agreement between the two independent annotators was [statistic and value]. The model used was [exact model ID and version]; its available output classes were [classes].

## Results

| Language group | N | Accuracy | Macro F1 |
|---|---:|---:|---:|
| French | [ ] | [ ] | [ ] |
| English | [ ] | [ ] | [ ] |
| Code-switched/Pidgin | [ ] | [ ] | [ ] |

[Explain the most important difference between groups in one or two sentences. Include the practical meaning, not just the metric names.]

## What went wrong

1. **[Failure category]:** “[Anonymised real example]” — [why the prediction was wrong].
2. **[Failure category]:** “[Anonymised real example]” — [why the prediction was wrong].
3. **[Failure category]:** “[Anonymised real example]” — [why the prediction was wrong].

## Limitations and next step

[State the dataset's limits, the model's language/class limitations, and the next practical step. Do not claim that 120 examples represent all Cameroonian customers.]
