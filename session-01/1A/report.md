# Project 1A — Does this model work here?

## Recommendation

[State whether the model should be used as-is, used with human review, or not used. Support the recommendation with the three language-group results.]

## What we tested

We evaluated the ready-made Hugging Face sentiment pipeline `pipeline("sentiment-analysis")` on 155 public text entries collected from Cameroon. The dataset contains 40 French and 40 English Google Play reviews for Glotelho, plus 75 Pidgin/code-switched comments from the WALLANG.237 YouTube channel. The YouTube comments are audience reactions to news content, not all product or service reviews.

The sentiment labels were first drafted with AI assistance and must be reviewed and confirmed by the student. [Add the second annotator's method and agreement result if available.] The model used was [model ID]; its output classes were [classes].

## Results

| Language group | N | Accuracy | Macro F1 |
|---|---:|---:|---:|
| French | 40 | [ ] | [ ] |
| English | 40 | [ ] | [ ] |
| Pidgin/code-switched | 75 | [ ] | [ ] |

[Explain the main difference between the groups in plain language.]

## What went wrong

1. **[Failure category]:** "[Anonymised example]" — [explanation].
2. **[Failure category]:** "[Anonymised example]" — [explanation].
3. **[Failure category]:** "[Anonymised example]" — [explanation].

## Limitations and next step

[Discuss the source difference, the small sample, the labels, and any language or sentiment classes the model cannot predict. State the next practical step.]
