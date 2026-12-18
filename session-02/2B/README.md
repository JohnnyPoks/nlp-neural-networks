# Project 2B — A Tokeniser for Cameroonian Pidgin

## Aim

Build three Byte Pair Encoding (BPE) tokenisers for Cameroon Pidgin English and compare their fertility with a standard multilingual tokeniser. The handbook requires at least 2,000 sentences, BPE vocabulary sizes of 1,000, 4,000 and 8,000, and fertility measured on the same held-out text.

## Data sources

1. **Parallel text:** [English-Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), using the `wes` column only for tokenizer training. The English `eng` column is retained as an alignment/reference field and is not added to the Pidgin training text. The dataset card reports 28,159 pairs and a CC BY 4.0 licence.
2. **Social-media text:** Pidgin-labelled comments from our Project 2A public YouTube comment collection. The existing collector and source list are reused; collect additional comments if there are not enough unique Pidgin examples.

The public dataset preview includes many religious/Bible-related examples. It is translated parallel text rather than a representative sample of spontaneous everyday conversation. Social-media comments provide a second, different text source, but they are also platform- and channel-dependent. Results must be interpreted as applying to this assembled corpus, not to every Cameroon Pidgin speaker or context.

**Attribution:** Attribute the Hugging Face dataset under CC BY 4.0 and cite the original [OPUS MT560 dataset](https://opus.nlpl.eu/MT560.php) and its source-paper/citation guidance. The OPUS MT560 project aggregates material from multiple corpora, so its acknowledgements and citations should be checked when preparing the final report. The Project 2A comments are public YouTube comments; record the channels and collection method, and do not claim consent or anonymisation that did not occur.

## Corpus preparation

Run commands from this folder. First install dependencies:

```bash
pip install -r requirements.txt
```

Collect more Project 2A comments if needed. From `session-02/2A`, run the existing collector (it appends and skips known comment IDs):

```bash
python collect_comments.py --videos 40 --comments 300 --dedupe-text
```

Then return to `session-02/2B` and assemble the corpus:

```bash
python prepare_corpus.py
```

The preparation script downloads the Hugging Face dataset using the `datasets` library, selects the Pidgin `wes` column, combines it with Pidgin-labelled Project 2A comments, removes exact duplicates after case-folding and whitespace normalisation, and selects 2,000 unique examples. It requires at least 500 unique social-media comments so both sources contribute meaningfully. If the available data do not meet the requirement, it stops and tells you to collect more rather than inventing or silently duplicating examples.

The script creates:
- `data/train.csv` — 80% training sentences
- `data/test.csv` — 20% held-out sentences
- `data/corpus_manifest.json` — source counts, split sizes, seed and text policy

The split is reproducible (seed 42 by default). Only the training split is used to learn BPE merges. The held-out split is used for fertility evaluation.

## Orthography and preprocessing

The current preparation policy trims leading/trailing whitespace and collapses repeated whitespace. It deliberately preserves spelling, punctuation, apostrophes and informal Pidgin forms. No automatic translation, spelling correction or aggressive normalisation is applied. This avoids silently converting Pidgin into Standard English. The report should describe observed spelling variants and explain that the corpus combines translated and social-media writing conventions.

## Train and evaluate

```bash
python train_tokenizers.py
```

The script trains BPE tokenisers with requested vocabulary sizes 1,000, 4,000 and 8,000 using Hugging Face `tokenizers`. It compares them with `FacebookAI/xlm-roberta-base` on the same held-out sentences. Fertility is:

```
total tokens produced / total whitespace-separated words
```

Outputs are saved under `tokenizers/`, including each tokenizer JSON and fertility results in CSV and JSON. The actual vocabulary size is reported because a small corpus may not provide enough distinct subword merges to reach every requested size.

## Status and limitations

The dataset preview has been inspected, but the complete Parquet dataset has not yet been downloaded and audited in this working environment. The scripts are committed; corpus preparation and tokenizer training must be run in an environment with internet access. Do not report fertility numbers until the scripts have been executed successfully.

The final report should include the actual corpus source counts, train/test sizes, observed orthographic variation, the fertility comparison table, and examples of Pidgin words split by XLM-R. Explain the results using actual examples from the corpus and, where possible, Pidgin grammar—not just the numeric gap.

## References

- Hugging Face dataset card: https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560
- OPUS MT560: https://opus.nlpl.eu/MT560.php
- OPUS MT560 paper: https://arxiv.org/abs/2104.00290
- Project handbook, Project 2B: corpus minimum, BPE vocabulary sizes, fertility comparison and orthography guidance.
