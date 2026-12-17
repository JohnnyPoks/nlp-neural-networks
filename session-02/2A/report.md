# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

## Problem
Cameroonian social media comments can contain French, English and Pidgin, sometimes within one comment. This project compares preprocessing and tokenisation methods on the collected comments.

## Dataset and language groups
The complete CSV contains 981 public YouTube comments. The current manually corrected language labels are:

| Language | Comments |
|---|---:|
| French | 293 |
| English | 341 |
| Pidgin | 347 |
| **Total** | **981** |

Two comments were genuinely code-switched. For this three-class analysis, they were assigned to English because English is the dominant language in both. This is a project-specific adaptation: the handbook's original instruction asks for four buckets (mostly French, mostly English, mostly Pidgin and mixed). The report should acknowledge this difference rather than claim the original four-way scheme was followed.

The notebook uses all 981 comments. A stratified 100-comment held-out set is used for evaluation; the remaining 881 comments build the vocabulary. This keeps the full collection in the analysis while maintaining each group's approximate proportions.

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
The comments come from the configured public YouTube sources, so the collection is source-dependent and does not represent all Cameroonian social media. The two mixed examples were assigned to their dominant language for this three-class comparison. The actual tokenisation results must be copied from a completed notebook run.
