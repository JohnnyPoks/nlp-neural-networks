# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

## Problem and approach
Cameroonian social media comments can combine French, English and Pidgin. This project builds a cleaning function and compares whitespace, French spaCy and multilingual XLM-R tokenisation using held-out vocabulary coverage.

## Dataset
The original collection contains 981 YouTube comments: 293 French, 341 English and 347 Pidgin. To include the handbook's fourth category, 327 synthetic Mixed examples were added by combining complete sentence segments from comments in different language groups. The final dataset has 1,308 rows. Synthetic rows are explicitly marked with their source IDs and split assignment; they are not naturally occurring mixed comments.

The split contains 1,177 vocabulary-building rows and 131 held-out rows. Each synthetic example remains in the same partition as all of its source comments, avoiding source-text leakage. This is an adaptation of the handbook's 500-comment collection target: all 981 collected comments were used, with 327 additional synthetic examples.

## Cleaning and tokenisation
The `clean(text)` function lowercases text, replaces URLs, phone numbers and emojis with placeholders, reduces repeated characters, removes punctuation and normalises whitespace. Negation is retained. No URL or phone-number patterns were found in the original comments, so those two replacement rules were implemented but were not exercised by this dataset. The cleaned text is tokenised using whitespace splitting, the French spaCy model and XLM-R.

## Results

**Overall held-out vocabulary/OOV results**

| Tokeniser | Training vocabulary | Held-out tokens | OOV tokens | OOV rate |
|---|---:|---:|---:|---:|
| Whitespace | 4,867 | 3,254 | 348 | 10.69% |
| French spaCy | 4,866 | 3,254 | 348 | 10.69% |
| Multilingual XLM-R | 4,412 | 4,230 | 254 | **6.00%** |

OOV means a token produced for a held-out comment was not observed in that tokeniser's training vocabulary. XLM-R produces more subword tokens, so its token count is not directly comparable to whitespace token counts; its lower OOV rate shows that subword segmentation covers more of the held-out forms.

**Held-out OOV rate by language group**

| Language group | Whitespace | French spaCy | XLM-R |
|---|---:|---:|---:|
| French | 21.27% | 21.27% | 10.64% |
| English | 12.73% | 12.73% | 8.35% |
| Pidgin | 3.82% | 3.82% | 1.95% |
| Mixed (synthetic) | 11.35% | 11.35% | 6.13% |

XLM-R had the lowest OOV rate in every group. French had the highest OOV rate, while Pidgin had the lowest. The French spaCy tokenizer did not improve on whitespace splitting after this cleaning pipeline: their measured results were identical. The low Pidgin OOV rate may reflect repeated expressions and the composition of these particular YouTube sources; it should not be generalised to Pidgin overall. The Mixed result is synthetic and must be interpreted cautiously.

## Five difficult tokens
The most frequent unseen whitespace/spaCy tokens in the held-out set included **ago (3), cousins (3), palace (2), happens (2) and apps (2)**. These are not necessarily segmentation errors; they are examples of ordinary words absent from the training vocabulary because of the limited corpus and the particular train/held-out split. XLM-R can represent many such forms as subword pieces, which helps explain its lower OOV rate.

## Three observed failure cases
1. **Emoji-only comment:** `😡😡😡 !` becomes `EMOJITOKEN EMOJITOKEN EMOJITOKEN`. The pipeline preserves the presence and count of emojis but loses the specific angry-emoji identity.
2. **French elision:** `l'Eglise ne doit pas se mêler de politique.` becomes `l eglise ne doit pas se mêler de politique`. Removing punctuation separates the elided article from the noun and loses the original apostrophe boundary.
3. **Pidgin spelling variation:** forms such as `trowey` and `troway` remain separate tokens. The cleaner does not know that they may be spelling variants of the same expression, so they can expand the vocabulary and contribute to OOV counts.

These cases show why cleaning should be conservative: normalisation removes noise, but it can also discard orthographic, expressive or lexical information.

Each case is an observed transformation from the saved pipeline. They are preprocessing failures (information loss or unresolved variation), not incorrect class predictions.

## Provenance, limitations and ethics
The original comments came from seven configured public YouTube channels/playlists. The collector did not store author handles, so the number of distinct commenters cannot be established. The text was retained as posted and was not anonymised at collection. The repository does not document a consent process. These are deviations from the handbook's stated data-collection requirements and must be acknowledged. The collection is source-dependent, and the synthetic Mixed examples cannot stand in for naturally occurring code-switching. Results should not be generalised to all Cameroonian social media.
