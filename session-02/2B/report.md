# Project 2B — A Tokeniser for Cameroonian Pidgin

## Purpose

This project investigates how well a tokeniser trained on Cameroonian Pidgin handles the language compared with a standard multilingual tokeniser. We assembled a 2,000-sample corpus, trained three BPE configurations and measured how many tokens each produced per whitespace-separated word.

## Dataset

The corpus contains **2,000 unique text samples** from two sources:

| Source | Samples |
|---|---:|
| Project 2A YouTube Pidgin comments | 943 |
| Hugging Face OPUS MT560 Pidgin dataset | 1,057 |
| **Total** | **2,000** |

The Project 2A data was filtered to Pidgin comments and split at clear sentence boundaries where possible. The [English–Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), derived from [OPUS MT560](https://opus.nlpl.eu/MT560.php), supplied the second source. Only its `wes` Pidgin column was used. Whitespace was normalised and duplicate samples were removed using case-insensitive matching. The final CSV contains two columns: `text` and `source`.

The 2,000 samples were split into 1,600 training samples and 400 held-out samples. The split was stratified by source and used random seed 42.

The two sources have different characteristics. OPUS MT560 is translated parallel text, while the YouTube data consists of public comments from a limited set of channels. The Project 2A collection did not document a consent process, and comments were not anonymised at collection. The corpus also retains source spelling variation rather than applying a single standardised Pidgin spelling convention. These limitations affect how broadly the results can be interpreted.

## Tokenisers and method

Three BPE tokenisers were trained using the Hugging Face `tokenizers` library, with requested vocabulary sizes of 1,000, 4,000 and 8,000. They were trained only on the training split. The held-out split was used for evaluation.

The comparison baseline was the standard multilingual XLM-R tokeniser, `FacebookAI/xlm-roberta-base`, with a vocabulary size of 250,002.

Fertility was calculated as the total number of tokens divided by the total number of whitespace-separated words. A lower fertility score means that fewer subword pieces are used per word.

## Results

The actual BPE vocabulary sizes were 1,000, 3,488 and 3,488. The 4,000 and 8,000 requests both reached 3,488 entries on this training corpus.

**Overall held-out fertility**

| Tokeniser | Actual vocabulary size | Tokens | Words | Fertility |
|---|---:|---:|---:|---:|
| Pidgin BPE (requested 1,000) | 1,000 | 10,766 | 7,031 | 1.5312 |
| Pidgin BPE (requested 4,000) | 3,488 | 8,332 | 7,031 | 1.1850 |
| Pidgin BPE (requested 8,000) | 3,488 | 8,332 | 7,031 | 1.1850 |
| XLM-R | 250,002 | 8,816 | 7,031 | 1.2539 |

**Fertility by source**

| Tokeniser | OPUS MT560 | Project 2A YouTube |
|---|---:|---:|
| Pidgin BPE (1,000) | 1.3688 | 1.8694 |
| Pidgin BPE (4,000) | 1.0962 | 1.3700 |
| Pidgin BPE (8,000) | 1.0962 | 1.3700 |
| XLM-R | 1.1914 | 1.3840 |

The BPE tokeniser with an actual vocabulary of 3,488 had the lowest overall fertility (1.1850), compared with 1.2539 for XLM-R. The 1,000-entry BPE had the highest fertility (1.5312). The results show that the larger BPE vocabulary achieved in this experiment segmented the held-out text into fewer pieces.

The YouTube samples had higher fertility than the OPUS samples for every tokeniser. For example, the 3,488-entry BPE scored 1.3700 on YouTube and 1.0962 on OPUS. Differences in writing style, spelling and source content may contribute to this gap, but this experiment does not establish its cause.

## Tokenisation examples and failure analysis

The XLM-R fragmentation analysis identified several frequent Pidgin forms that were split into smaller pieces. Three examples from the held-out data are:

| Pidgin form | XLM-R segmentation | Observation |
|---|---|---|
| `weh` | `we` + `h` | The common Pidgin word is split into a word-like fragment and a single letter. |
| `dey` | `de` + `y` | The split does not represent a useful boundary in this Pidgin form. |
| `pikin` | `pik` + `in` | The word meaning “child” is divided into pieces that do not represent its meaning or a clear grammatical boundary. |

These are actual tokenisation outputs. Their interpretation as language-specific failures should be checked by a fluent Pidgin speaker; a word being split into multiple pieces is not automatically an error. Other frequent candidates included `wey`, `wonna`, `wuna`, `pipul` and `kontri`.

## Discussion and limitations

The corpus-trained BPE tokeniser achieved lower fertility than XLM-R at the largest vocabulary size it could actually learn. However, the requested 8,000-entry vocabulary was not reached. The 4,000 and 8,000 configurations therefore had the same actual vocabulary size and identical results; this experiment cannot show how a genuine 8,000-entry tokeniser would perform.

The higher fertility on YouTube comments suggests that this part of the corpus was more difficult for the tested tokenisers than the OPUS text. The sources are not directly equivalent: one contains public comments and the other translated parallel text. The OPUS dataset may also reflect the domain of the translated material rather than everyday conversation.

The handbook asks for an orthographic convention to be chosen and applied consistently. This experiment normalised whitespace and duplicates but retained the spelling used in the source texts. Pidgin spelling variation therefore remains a limitation and may influence the vocabulary and fertility measurements. The corpus is also limited to the selected sources and should not be treated as representative of all Cameroonian Pidgin.

Fertility measures segmentation length; it does not show whether a tokeniser understands Pidgin or improves performance on a downstream task. The results are limited to this assembled corpus.

## Project files

- [Notebook — corpus preparation, BPE training and evaluation](notebook.ipynb)
- [Dataset — 2,000 Pidgin samples](project_2b_pidgin.csv)
- [Project README](README.md)

The notebook contains the corpus preparation, training outputs, fertility tables and XLM-R fragmentation candidates.
