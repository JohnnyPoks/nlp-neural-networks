# Project 2B — A Tokeniser for Cameroonian Pidgin

## Aim

Build three Byte Pair Encoding (BPE) tokenisers for Cameroonian Pidgin English and compare their fertility with a standard multilingual tokeniser. The lecturer's handbook requires at least 2,000 sentences, BPE vocabulary sizes of 1,000, 4,000 and 8,000, and a fertility comparison on the same held-out text.

## Files

- `notebook.ipynb` — **main entry point**; run from top to bottom in Google Colab.
- `prepare_corpus.py` — one supporting script that prepares the 2,000-sample corpus.
- `requirements.txt` — pinned Python dependencies.
- `report.md` — report template to complete after the notebook has run.

The notebook downloads the supporting script and Project 2A CSV when they are not already present. It then downloads the Hugging Face dataset automatically through the `datasets` library.

## Data sources

1. **Project 2A Pidgin comments:** rows manually labelled `Pidgin` in `session-02/2A/project_2a_comments.csv`. The current Project 2A file contains 347 rows labelled Pidgin (the script extracts sentence-like segments from these comments).
2. **English–Cameroon Pidgin Parallel Dataset:** [Hugging Face dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), using the `wes` column only. The `eng` column is not included in tokenizer training. The dataset card reports 28,159 pairs and a CC BY 4.0 licence. Original source: [OPUS MT560](https://opus.nlpl.eu/MT560.php).

The corpus builder keeps source labels, removes exact duplicates after case-folding and whitespace normalisation, includes the available Project 2A Pidgin samples, and fills the remaining places from OPUS MT560 to create exactly 2,000 unique samples. It stops if 2,000 unique samples cannot be assembled. It does not fabricate examples.

## Run in Google Colab

1. Open `notebook.ipynb` in Google Colab.
2. Run all cells from top to bottom.
3. The notebook installs the pinned dependencies, downloads the required data, builds the corpus, creates an 80/20 train/test split, trains all three BPE tokenisers, and evaluates XLM-R.
4. Review the source counts and examples before interpreting the results.
5. Use the generated tables and examples to complete `report.md`.

The notebook saves the local corpus and split under `data/`, and tokeniser files, fertility results, and fragmentation candidates under `outputs/`. These generated files are local run outputs; they are not required to be committed.

## Method

- Corpus size: exactly 2,000 unique samples.
- Split: 80% training and 20% held-out test, stratified by source, random seed 42.
- Training: Hugging Face `tokenizers` BPE with requested vocabulary sizes 1,000, 4,000 and 8,000.
- Baseline: `FacebookAI/xlm-roberta-base`.
- Fertility: total subword tokens divided by total whitespace-separated words, measured on the same held-out samples.
- Orthography: trim and collapse whitespace only. Preserve Pidgin spelling, punctuation, apostrophes and informal forms.

## Interpretation and limitations

The two sources represent different writing conditions. Project 2A contains public YouTube comments and reflects platform/channel selection. OPUS MT560 is translated parallel text, not spontaneous everyday conversation; its content may be domain-skewed. Report the source composition and interpret results as applying to this assembled corpus, not to all Pidgin speakers or contexts.

A lower fertility score means fewer tokens per whitespace-delimited word; it does not by itself prove better language understanding. The notebook lists XLM-R fragmentation candidates, but a fluent Pidgin speaker must validate which splits are genuinely unhelpful and explain them using actual language examples.

The Project 2A comments were collected from public YouTube sources without a documented consent process and were not anonymised at collection. Reusing them does not remove that limitation. The handbook states that public visibility is not consent and that raw personal data should not be republished. This project therefore records the source limitation rather than claiming full ethics compliance. Do not add new raw comment dumps to the public repository.

## Attribution

- [English–Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), licensed CC BY 4.0; credit the dataset creator and retain attribution.
- [OPUS MT560](https://opus.nlpl.eu/MT560.php) and its original paper/citation guidance: https://arxiv.org/abs/2104.00290.
- Project 2A YouTube comments: reuse of the team's earlier collection; channel/source details are recorded in the Project 2A source manifest.
