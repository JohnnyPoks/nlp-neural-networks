# Project 2B — A Tokeniser for Cameroonian Pidgin

## Purpose

This project compares BPE tokenisers trained on Cameroonian Pidgin with the multilingual XLM-R tokeniser. We measured tokenisation fertility on held-out text and examined how the results differ between translated OPUS text and public YouTube comments.

## Dataset

The final corpus contains **28,975 unique text samples** from two sources:

| Source | Samples | Share |
|---|---:|---:|
| Project 2A YouTube Pidgin comments | 943 | 3.25% |
| Hugging Face OPUS MT560 Pidgin dataset | 28,032 | 96.75% |
| **Total** | **28,975** | **100%** |

The Project 2A data was filtered to Pidgin comments and split at sentence boundaries where possible. The [English–Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), derived from [OPUS MT560](https://opus.nlpl.eu/MT560.php), supplied the second source. Only its `wes` Pidgin column was used. Text was normalised with Unicode NFC and whitespace normalisation, and case-insensitive duplicates were removed. Original spellings, case, punctuation and tone marks were preserved. The final CSV has two columns: `text` and `source`.

The corpus was split 80/20 with random seed 42, stratified by source:

| Split | OPUS MT560 | Project 2A YouTube | Total |
|---|---:|---:|---:|
| Training | 22,426 | 754 | 23,180 |
| Held-out test | 5,606 | 189 | 5,795 |

This is a strongly imbalanced corpus. OPUS contributes 96.75% of all samples. The held-out word counts also show the imbalance: 128,405 OPUS words compared with 2,549 YouTube words. Therefore, the overall fertility score is dominated by translated OPUS text and should not be interpreted as an equally weighted measure of everyday Cameroonian Pidgin. The YouTube sample is small and comes from a limited set of public channels.

The imbalance is also visible in the held-out word counts: OPUS contributes 128,405 of 130,954 words (98.05%), while YouTube contributes 2,549 words (1.95%). Because the BPE tokenisers were trained on the same source proportions, the learned merges are likely to reflect OPUS text much more strongly than the smaller YouTube sample. Stratifying the split by source preserves the proportions; it does not remove this imbalance. The overall fertility score is therefore mainly an OPUS result.

The two sources also differ in style and domain. OPUS MT560 is translated parallel text, and its examples include substantial religious material. YouTube comments are spontaneous public comments. These differences may affect spelling, vocabulary and sentence structure. The Project 2A collection did not document a consent process, and comments were not anonymised at collection. The corpus is not representative of all Cameroonian Pidgin speakers or contexts.

## Tokenisers and method

Three Byte-Level BPE tokenisers were trained using the Hugging Face `tokenizers` library, with requested vocabulary sizes of 1,000, 4,000 and 8,000. The trainer used `min_frequency=1`, allowing pairs seen once to be considered. All three requested vocabulary sizes were reached.

The comparison baseline was `FacebookAI/xlm-roberta-base`, with a vocabulary size of 250,002. All tokenisers were evaluated on the same held-out split.

Fertility was calculated as total produced tokens divided by total whitespace-separated words. Lower fertility means fewer subword pieces per word; it does not measure language understanding.

## Results

**Actual BPE vocabulary sizes**

| Requested size | Actual size |
|---:|---:|
| 1,000 | 1,000 |
| 4,000 | 4,000 |
| 8,000 | 8,000 |

**Overall held-out fertility**

| Tokeniser | Vocabulary size | Tokens | Words | Fertility |
|---|---:|---:|---:|---:|
| Pidgin BPE 1,000 | 1,000 | 171,770 | 130,954 | 1.3117 |
| Pidgin BPE 4,000 | 4,000 | 137,046 | 130,954 | 1.0465 |
| Pidgin BPE 8,000 | 8,000 | 133,646 | 130,954 | 1.0206 |
| XLM-R | 250,002 | 157,924 | 130,954 | 1.2060 |

**Fertility by source**

| Tokeniser | OPUS MT560 | Project 2A YouTube |
|---|---:|---:|
| Pidgin BPE 1,000 | 1.2951 | 2.1455 |
| Pidgin BPE 4,000 | 1.0383 | 1.4606 |
| Pidgin BPE 8,000 | 1.0155 | 1.2746 |
| XLM-R | 1.2033 | 1.3374 |

The 8,000-entry BPE had the lowest overall fertility (1.0206), followed by the 4,000-entry BPE (1.0465), 1,000-entry BPE (1.3117) and XLM-R (1.2060). The larger BPE vocabularies reduced the number of subword pieces per word on this held-out corpus.

The source-level results tell a more careful story. The BPE tokenisers have lower fertility than XLM-R on OPUS text. On the YouTube subset, however, XLM-R (1.3374) has lower fertility than the 1,000-entry and 4,000-entry BPE tokenisers; only the 8,000-entry BPE (1.2746) is lower. This shows why the overall result alone is insufficient: the small YouTube subset behaves differently, and it contributes only 3.25% of the corpus.

## XLM-R fragmentation examples

The analysis identified frequent held-out forms that XLM-R splits into multiple pieces:

| Pidgin form | XLM-R segmentation | Frequency |
|---|---|---:|
| `weh` | `we` + `h` | 3,248 |
| `helep` | `hele` + `p` | 534 |
| `dey` | `de` + `y` | 444 |
| `pipul` | `pi` + `pul` | 306 |
| `pikin` | `pik` + `in` | 272 |

These are candidate fragmentations, not automatically tokenizer errors. A fluent Pidgin speaker should verify whether each split is linguistically unhelpful. For example, splitting `weh` into `we` and `h` does not correspond to a meaningful boundary in the Pidgin word.

## Three observed tokenisation failure cases

The following are real held-out Pidgin word forms for which the multilingual XLM-R tokenizer produced fragmented pieces. They are tokenizer failure examples in the sense that the segmentation does not preserve the whole lexical form; they are not downstream classification errors.

1. **`weh` → `we` + `h` (3,248 occurrences):** the split does not represent a useful morpheme boundary in the Pidgin form and may make a frequent lexical item harder for a downstream model to represent consistently.
2. **`helep` → `hele` + `p` (534 occurrences):** the final character is separated without an evident linguistic boundary, so the segmentation is driven by the multilingual vocabulary rather than Pidgin morphology.
3. **`dey` → `de` + `y` (444 occurrences):** the common Pidgin form is split into pieces that do not correspond to meaningful subword units in this usage.

These examples should be treated as candidate linguistic failures pending confirmation by a fluent Pidgin speaker. Fertility alone cannot establish that a segmentation is linguistically wrong.

## Discussion and limitations

The experiment successfully trained all three requested BPE vocabulary sizes: 1,000, 4,000 and 8,000. The 8,000-entry tokenizer produced the lowest overall fertility (1.0206), compared with 1.0465 for the 4,000-entry tokenizer, 1.3117 for the 1,000-entry tokenizer and 1.2060 for XLM-R. However, OPUS supplies 96.75% of the samples and 98.05% of the held-out words, so the overall result mainly reflects translated OPUS text rather than the smaller YouTube source.

The YouTube subset has higher fertility for the two smaller BPE tokenisers and lower fertility for XLM-R than the OPUS subset. This suggests that performance on translated text does not automatically transfer to spontaneous comments. However, the YouTube sample is too small to support a broad conclusion about everyday Pidgin.

The next improvement should be to collect more varied, naturally occurring Pidgin from additional sources and speakers, then evaluate with a more balanced held-out set. A source-balanced evaluation (or separate source-specific scores, as shown above) would make the comparison more informative. We should not duplicate YouTube comments or artificially create spelling variants just to increase its share.

The orthographic policy used here is conservative rather than a standardised spelling system. It preserves the forms found in the sources, so spelling variation remains in the corpus. Fertility measures segmentation length; it does not show whether a tokenizer understands Pidgin or improves a downstream task.

## Project files

- [Notebook — corpus preparation, BPE training and evaluation](notebook.ipynb)
- [Dataset — generated Pidgin corpus](project_2b_pidgin.csv)
- [Project README](README.md)

The notebook contains the corpus preparation, training outputs, fertility tables and XLM-R fragmentation candidates.
