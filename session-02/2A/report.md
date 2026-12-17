# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

## Problem
A single Cameroonian social media comment can mix French, English and Pidgin. This project examines how preprocessing and tokenisation affect the way these comments are represented.

## Dataset
The collected CSV contains 981 public YouTube comments from the configured Cameroonian channels and playlists. The current language-label distribution is:

| Language group | Comments |
|---|---:|
| Mostly French | 272 |
| Mostly English | 362 |
| Mostly Pidgin | 306 |
| Mixed | 41 |
| **Total** | **981** |

The labels were updated using language-pattern rules for French, English and Cameroonian Pidgin. Pidgin-dominant comments were moved out of Mixed when the text did not show substantial use of another language. These rules help identify likely language patterns, but they are not a substitute for the handbook's required human annotation. The small Mixed group (9 comments) also means its held-out OOV rate will be based on very few examples. The labels should be checked by a fluent speaker before being described as manually verified.

The notebook selects a reproducible 500-comment analysis sample from the full collection. It uses 400 comments for vocabulary building and 100 held-out comments for evaluation.

## Preprocessing
The `clean(text)` function lowercases text, replaces URLs, phone numbers and emojis with placeholders, reduces repeated characters, removes punctuation and normalises whitespace. Negation words are retained. Before-and-after examples are displayed in the notebook.

## Tokenisers compared
1. Whitespace splitting.
2. French-trained spaCy tokenizer.
3. Multilingual XLM-R tokenizer.

## Results
[Run the notebook and insert the overall vocabulary/OOV table and the OOV rates broken down by language group.]

## Five difficult tokens
[Use the held-out examples and OOV counts from the notebook to identify five difficult tokens and explain why they are difficult.]

## Limitations
The dataset consists of public YouTube comments from the configured sources. It is source-dependent and does not represent all Cameroonian social media. The rule-based labels still require human confirmation, especially for short comments and code-switched examples. The notebook results have not yet been recorded in this report; they must be copied from an actual notebook run.
