# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

## Problem
A single Cameroonian social media comment can mix French, English and Pidgin. This project examines how preprocessing and tokenisation affect the way these comments are represented.

## Dataset
The dataset contains [N] short comments. They were obtained from [source / classmates]. Each comment was assigned one of four language-mix labels: mostly French, mostly English, mostly Pidgin or mixed. Identifying information was removed before analysis.

## Preprocessing
The `clean(text)` function lowercases text, replaces URLs, phone numbers and emojis with placeholders, reduces repeated characters, removes punctuation and normalises whitespace. Negation words are retained.

## Tokenisers compared
1. Whitespace splitting.
2. French-trained spaCy tokenizer.
3. Multilingual XLM-R tokenizer.

The dataset was split into a vocabulary-building set and a held-out set of 100 comments. Vocabulary size and OOV rate were measured for each method, with results also broken down by language mix.

## Results
[Insert the overall and per-language OOV tables from the notebook.]

## Five difficult tokens
[Insert five examples and explain why the cleaning/tokenisation pipeline handled them poorly.]

## Limitations
[State the dataset source, whether comments were public or classroom-written, the sample size, and any limitations. Do not generalise the results to all Cameroonian social media.]
