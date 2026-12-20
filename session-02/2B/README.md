# Project 2B — A Tokeniser for Cameroonian Pidgin

## Aim

Assemble at least 2,000 Cameroonian Pidgin text samples (the notebook now uses all eligible unique samples available from both sources), train Byte Pair Encoding (BPE) tokenisers with requested vocabulary sizes of 1,000, 4,000 and 8,000, and compare their fertility with the standard multilingual XLM-R tokeniser.

## Files

- `notebook.ipynb` — the complete workflow: dataset construction, validation, tokeniser training, evaluation and inspection.
- `project_2b_pidgin.csv` — generated and downloaded from the notebook; exactly two columns: `text` and `source`.
- `report.md` — one-page report template to complete using actual notebook results.

## Run the project in Google Colab

1. Open `notebook.ipynb` in Google Colab.
2. In **Runtime → Change runtime type**, select **T4 GPU** (or another available GPU) and save.
3. Run the notebook from the first cell, in order.

The notebook installs its dependencies. It then:

1. Loads `session-02/2A/project_2a_comments.csv` directly from this GitHub repository and extracts rows labelled `Pidgin`.
2. Downloads `michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560` from Hugging Face and uses only the `wes` column.
3. Splits Project 2A comments at clear sentence boundaries, normalises whitespace and removes case-insensitive exact duplicates.
4. Combines all eligible unique Project 2A and Hugging Face samples instead of stopping at 2,000.
5. Creates a corpus of at least 2,000 unique samples with only `text` and `source` columns, then prompts you to download `project_2b_pidgin.csv`.
6. Creates a reproducible 80/20 train/test split (seed 42), stratified by source.
7. Trains BPE tokenisers with requested vocabulary sizes 1,000, 4,000 and 8,000.
8. Compares held-out fertility against `FacebookAI/xlm-roberta-base` and displays candidate XLM-R fragmentations for manual analysis.

**GPU note:** select a GPU runtime as described above. The BPE implementation and fast tokenizer evaluation used here run on the CPU, so a GPU is not expected to accelerate these particular steps. No language model is trained.

Fertility is total produced tokens divided by total whitespace-separated words. Lower fertility means fewer subword pieces per word; it does not by itself demonstrate better language understanding.

## Data sources and limitations

The Project 2A source is a limited set of public YouTube comments and is platform/channel dependent. The Hugging Face dataset contains translated parallel text, not spontaneous everyday conversation, and its preview includes religious material. The assembled corpus therefore represents two different writing conditions. Report their source counts separately and do not generalise the results to all Cameroon Pidgin speakers or contexts.

Orthographic policy: apply Unicode NFC and whitespace normalisation, while preserving source spellings, case, punctuation and tone marks. This is a conservative preservation policy, not a standardised Pidgin spelling system. The Project 2A comments were collected without a documented consent process and were not anonymised at collection. This limitation remains relevant when reusing them. Do not publish additional raw comment dumps.

## Attribution

- [English–Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), CC BY 4.0.
- [OPUS MT560](https://opus.nlpl.eu/MT560.php) and its original citation guidance: https://arxiv.org/abs/2104.00290.
- Project 2A YouTube comments: reuse of the team's earlier collection; see the Project 2A source documentation.
