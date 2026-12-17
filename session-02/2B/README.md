# Project 2B — A Tokeniser for Cameroonian Pidgin

## Selected language and dataset

**Language:** Cameroon Pidgin English.

**Initial corpus candidate:** [English-Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560).

The Hugging Face dataset card reports 28,159 English–Cameroon Pidgin sentence pairs, with the Pidgin side identified by the language code `wes`. It is derived from OPUS MT560 and is marked CC BY 4.0. The dataset card asks users to cite the original OPUS MT560 citation guidance as well as attribute the dataset.

## Planned method

1. Download and inspect the dataset before using it.
2. Use the Pidgin (`wes`) column as the corpus for training. Keep the English column for alignment and quality checks, not as Pidgin training text.
3. Audit missing rows, duplicates, sentence lengths, language consistency, spelling variation and source/domain bias.
4. Decide and document a consistent orthographic normalisation policy. Avoid aggressive normalisation that would erase genuine Pidgin forms.
5. Deduplicate the usable Pidgin sentences and create a reproducible train/held-out split.
6. Train Hugging Face BPE tokenisers with vocabulary sizes of 1,000, 4,000 and 8,000.
7. Measure fertility (tokens per whitespace-delimited word) for each trained tokeniser and a standard multilingual tokeniser on the same held-out Pidgin sentences.
8. Inspect examples where the standard tokenizer fragments Pidgin words and explain the results with reference to Pidgin spelling and morphology.

## Important limitations to investigate

The corpus is parallel translation data, not a sample of spontaneous everyday conversation. The dataset preview contains many religious-text examples, so we must measure how strongly the corpus is dominated by that domain before describing it as a general Cameroon Pidgin corpus. The dataset has one published train split; our evaluation split will be created reproducibly from the downloaded rows.

The reported 28,159 rows are the dataset card's total, not the number of unique, clean Pidgin sentences. The usable sentence count will be reported only after inspection and deduplication.

## Status

Dataset selected as the leading candidate. Corpus inspection, cleaning decisions, tokenizer training and fertility measurements have not yet been completed.
