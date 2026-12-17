# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

## Problem
Cameroonian social media comments can contain French, English and Pidgin, sometimes within one comment. This project compares preprocessing and tokenisation methods on the collected comments and a clearly identified synthetic Mixed group.

## Dataset and language groups
The original CSV contained 981 public YouTube comments. Their manually corrected labels were retained unchanged:

| Original language group | Comments |
|---|---:|
| French | 293 |
| English | 341 |
| Pidgin | 347 |
| **Original total** | **981** |

To include the fourth language-mix category in the handbook, 327 synthetic Mixed examples were constructed by combining complete sentence segments from original comments belonging to different language groups. The sentence segments are separated by an em dash; their original wording is retained. The source IDs and partition are recorded in `source_basis`.

| Working group | Rows |
|---|---:|
| French | 293 |
| English | 341 |
| Pidgin | 347 |
| Mixed (synthetic) | 327 |
| **Combined total** | **1,308** |

The Mixed rows are constructed examples, not naturally observed code-switched comments. This is an explicit adaptation of the collection: the handbook's four groups are represented, but only the first three groups are original collected comments. The project uses all 981 original comments rather than limiting the analysis to 500 rows.

A reproducible, approximately 10% holdout is selected from the original comments by language group. Synthetic examples remain in the same partition as all their source comments to avoid source-text leakage. This produces 1,177 vocabulary-building rows and 131 held-out rows. The held-out set includes 98 original comments and 33 synthetic Mixed examples.

## Preprocessing
The `clean(text)` function lowercases text, replaces URLs, phone numbers and emojis with placeholders, reduces repeated characters, removes punctuation and normalises whitespace. Negation words are retained. Before-and-after examples are displayed in the notebook.

## Tokenisers compared
1. Whitespace splitting.
2. French-trained spaCy tokenizer.
3. Multilingual XLM-R tokenizer.

## Results
[Run the notebook and insert the overall vocabulary/OOV table and OOV rates by language group.]

## Five difficult tokens
[Use the held-out examples and OOV counts from the notebook to identify five difficult tokens and explain why they are difficult.]

## Limitations
The original comments come from configured public YouTube sources, so the collection is source-dependent and does not represent all Cameroonian social media. Synthetic Mixed examples are useful for controlled tokenisation tests but do not measure the behaviour of naturally occurring code-switching. The project extends the handbook's 500-row collection size by using the full 981 original comments plus 327 synthetic examples. Actual tokenisation results and the five difficult tokens must be copied from a completed notebook run.
