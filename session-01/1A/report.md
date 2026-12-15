# Project 1A — Does this model work here?

## Recommendation

The default model should not be used as the sentiment tool for all three groups. It performs reasonably on the English reviews, but its results are weaker on French and Pidgin/code-switched text. A multilingual three-class model would be a better next model to test.

## What we tested

We ran the default Hugging Face `sentiment-analysis` pipeline on 155 public text entries collected from Cameroon:

- 40 French Glotelho Google Play reviews.
- 40 English Glotelho Google Play reviews.
- 75 Pidgin/code-switched comments from the WALLANG.237 YouTube channel.

The French and English entries are app reviews. The Pidgin entries are public audience comments on news videos. Facebook and TikTok searches did not provide a practical source of Pidgin comments, so YouTube comments were used instead. They are not product reviews, which is a limitation when comparing the groups.

The labels in the CSV are working reference labels, not independently verified human annotations. The scores below measure agreement with those labels and should be interpreted accordingly.

**Model:** `distilbert/distilbert-base-uncased-finetuned-sst-2-english`

This model predicts only positive and negative sentiment. It has no neutral class.

## Results

| Language group | Entries | Accuracy | Macro F1 |
|---|---:|---:|---:|
| French | 40 | 52.50% | 0.387 |
| English | 40 | 87.50% | 0.577 |
| Pidgin/code-switched | 75 | 58.67% | 0.429 |

The model performed best on the English reviews. Its accuracy was lower on French and Pidgin/code-switched text. It did not predict neutral for any entry, so neutral reference labels were always counted as incorrect. This also affects the macro F1 scores.

There were **55 incorrect predictions out of 155 entries**.

## Examples of incorrect predictions

1. **French — mixed or nuanced review:** "Bonne application e-com Je comprends pas comment les gens font pour pas aimer 5⭐ mériter" was labelled positive but predicted negative (94.37% confidence).
2. **English — positive review:** "The application is great for shopping, fast ..." was labelled positive but predicted negative (99.38% confidence).
3. **Pidgin/code-switched — local expression:** "Asweh di Yango app na better thing. Make government juh bring the thing back ya" was labelled positive but predicted negative (99.82% confidence).

The confidence scores show that the model can be strongly confident even when its prediction does not match the reference label.

## Limitations and next step

The dataset is small, the Pidgin comments come from a different context than the product reviews, and the reference labels have not been independently validated. The model is also English-only and binary, so it cannot represent neutral sentiment and is not suitable for a fair three-group comparison.

A multilingual three-class model should be tested next. Its results should be compared on the same dataset and against the same reference labels before deciding whether it performs better. The current results are a useful baseline, not proof that sentiment analysis cannot work on Cameroonian text.
