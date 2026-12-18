# Project 2B — A Tokeniser for Cameroonian Pidgin

**Course:** MCF683 — NLP for Neural Networks  
**Language:** Cameroonian Pidgin English  
**Team members:** [Add names]  
**Date:** [Add date]

## 1. Problem and objective

This project trains Byte Pair Encoding (BPE) tokenisers for Cameroonian Pidgin and compares their fertility with the standard multilingual XLM-R tokeniser. The objective is to examine how well each tokeniser represents Pidgin words as subword units.

## 2. Dataset and sources

The corpus contains **[actual count] unique samples**:

| Source | Samples |
|---|---:|
| Project 2A Pidgin YouTube comments | [from corpus manifest] |
| OPUS MT560 Cameroon Pidgin (`wes`) | [from corpus manifest] |
| **Total** | **2,000** |

The Project 2A source consists of public YouTube comments previously collected and manually labelled as Pidgin. The parallel source is the [English–Cameroon Pidgin dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), derived from [OPUS MT560](https://opus.nlpl.eu/MT560.php). Only the Pidgin `wes` column was used for tokenizer training; English parallel sentences were excluded.

The corpus was deduplicated using case-insensitive exact matching after whitespace normalisation. Spelling and punctuation were otherwise preserved. The split used seed 42: 80% training and 20% held-out testing.

**Data limitations:** OPUS consists of translated parallel text and may be domain-skewed; YouTube comments reflect a limited set of channels and commenters. The Project 2A collection did not document a consent process and was not anonymised at collection. These limitations must be acknowledged; the corpus is not representative of all Cameroon Pidgin.

## 3. Method

Three BPE tokenisers were trained using Hugging Face `tokenizers` with requested vocabulary sizes of 1,000, 4,000 and 8,000. Their fertility was measured on the held-out set and compared with `FacebookAI/xlm-roberta-base`.

Fertility was calculated as:

`Fertility = total number of tokens / total number of whitespace-separated words`

A lower fertility indicates that words are represented using fewer subword tokens on average. It does not independently measure semantic quality.

## 4. Results

### Corpus split

| Partition | Number of samples |
|---|---:|
| Training (80%) | [actual notebook output] |
| Held-out test (20%) | [actual notebook output] |

### Fertility comparison

Copy the actual values from `outputs/fertility_results.csv` after running the notebook.

| Tokeniser | Actual vocabulary size | Held-out tokens | Held-out words | Fertility |
|---|---:|---:|---:|---:|
| Cameroon Pidgin BPE (1,000) | [ ] | [ ] | [ ] | [ ] |
| Cameroon Pidgin BPE (4,000) | [ ] | [ ] | [ ] | [ ] |
| Cameroon Pidgin BPE (8,000) | [ ] | [ ] | [ ] | [ ] |
| XLM-R | [ ] | [ ] | [ ] | [ ] |

Briefly explain which tokeniser had the lowest fertility and whether the result differed between the YouTube and OPUS portions of the held-out set.

## 5. Tokenisation examples and failure analysis

Use real examples from `outputs/xlmr_fragmentation_candidates.csv` and the notebook. Have a fluent Pidgin speaker validate each case.

| Original Pidgin word / sentence | XLM-R pieces | Why this split is unhelpful (language-based explanation) |
|---|---|---|
| [Real example 1] | [Actual pieces] | [Explain] |
| [Real example 2] | [Actual pieces] | [Explain] |
| [Real example 3] | [Actual pieces] | [Explain] |

Do not call every multi-piece token a failure. Explain the spelling or grammatical information that is lost or fragmented.

## 6. Conclusion and limitations

Summarise what the fertility comparison shows for this corpus. Discuss the influence of the two different data sources, spelling variation, the small training sample, and the limitations of fertility as a metric. State that the findings apply to this assembled dataset and should not be generalised to all Cameroon Pidgin writing.

## 7. References

- michsethowusu, *English-Cameroon Pidgin Parallel Dataset*, Hugging Face Datasets, CC BY 4.0.
- OPUS, *MT560*, https://opus.nlpl.eu/MT560.php; original paper: https://arxiv.org/abs/2104.00290.
- MCF683 Project and Case Study Handbook, Project 2B.
