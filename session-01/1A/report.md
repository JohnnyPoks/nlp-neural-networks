# Project 1A — Does this model work here?

## Recommendation

[Based on the results, state whether the model can be used as-is, should be used with human review, or is unsuitable for this data.]

## What we tested

We tested the default Hugging Face sentiment-analysis pipeline on 155 public text entries collected from Cameroon. The dataset contains 40 French and 40 English reviews of the Glotelho app from Google Play, and 75 Pidgin/code-switched comments from the WALLANG.237 YouTube channel.

The French and English entries are app reviews. The Pidgin entries are public audience comments on news videos. They were used because searches on Facebook and TikTok did not provide a practical source of Pidgin comments. They are not product reviews, so the three groups do not have exactly the same source context.

The labels in the CSV are working reference labels. The reported scores measure agreement with those labels, so they depend on their quality.

Model: [model name]

## Results

| Language group | Entries | Accuracy | Macro F1 |
|---|---:|---:|---:|
| French | 40 | [ ] | [ ] |
| English | 40 | [ ] | [ ] |
| Pidgin/code-switched | 75 | [ ] | [ ] |

[Briefly compare the results across the three groups.]

## Incorrect predictions

1. **[Error type]:** "[Example]" — [Why the prediction was incorrect.]
2. **[Error type]:** "[Example]" — [Why the prediction was incorrect.]
3. **[Error type]:** "[Example]" — [Why the prediction was incorrect.]

## Limitations and next step

[Explain the difference in data sources, the dataset size, the working sentiment labels and any sentiment class the model cannot predict. Give a practical recommendation.]
