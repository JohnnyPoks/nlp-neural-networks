# Project 2B — A Tokeniser for Cameroonian Pidgin

**Course:** MCF683 — NLP for Neural Networks  
**Language:** Cameroonian Pidgin English  
**Team members:** [Add names]  
**Date:** [Add date]

## 1. Objective

Assemble a corpus of at least 2,000 Cameroonian Pidgin text samples, train BPE tokenisers using requested vocabulary sizes of 1,000, 4,000 and 8,000, and compare their fertility with a standard multilingual tokeniser (XLM-R).

## 2. Dataset

The notebook constructs a corpus of 2,000 unique samples from two sources.

| Source | Samples |
|---|---:|
| Project 2A YouTube Pidgin comments (`project_2a_youtube`) | [actual notebook output] |
| Hugging Face OPUS MT560 Pidgin (`opus_mt560_huggingface`) | [actual notebook output] |
| **Total** | **2,000** |

The notebook loads the Project 2A CSV from the team's GitHub repository and extracts rows labelled Pidgin. It also loads the [English–Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), derived from [OPUS MT560](https://opus.nlpl.eu/MT560.php), and uses only its `wes` Pidgin column. Project 2A comments are split at clear sentence boundaries where possible. Exact duplicates are removed using case-insensitive matching after whitespace normalisation. The final CSV contains only `text` and `source`.

**Limitations:** OPUS MT560 is translated parallel text rather than spontaneous conversation and may be domain-skewed. The YouTube comments reflect a limited set of channels and commenters. The Project 2A collection did not document a consent process and the comments were not anonymised at collection. These limitations must be considered when interpreting the results.

## 3. Method

The 2,000 samples are divided into 80% training and 20% held-out testing, stratified by source with random seed 42. BPE tokenisers are trained only on the training split. The held-out split is used for fertility evaluation.

Fertility is calculated as:

`Fertility = total number of tokens / total number of whitespace-separated words`

A lower score means fewer subword tokens per whitespace-separated word. It is not, by itself, a measure of semantic quality or language understanding.

## 4. Results

### Dataset split

| Partition | Samples |
|---|---:|
| Training | [actual notebook output] |
| Held-out test | [actual notebook output] |

### Fertility comparison

Copy the actual values from the notebook's `outputs/fertility_results.csv`.

| Tokeniser | Actual vocabulary size | Tokens | Words | Fertility |
|---|---:|---:|---:|---:|
| Cameroon Pidgin BPE (1,000) | [ ] | [ ] | [ ] | [ ] |
| Cameroon Pidgin BPE (4,000) | [ ] | [ ] | [ ] | [ ] |
| Cameroon Pidgin BPE (8,000) | [ ] | [ ] | [ ] | [ ] |
| XLM-R | [ ] | [ ] | [ ] | [ ] |

Also compare fertility separately for the YouTube and OPUS portions of the held-out data.

## 5. Tokenisation examples and failure analysis

Use real examples from the notebook's XLM-R fragmentation candidates. A fluent Pidgin speaker should validate each case. Do not call every multi-piece token a failure; explain why the segmentation is linguistically unhelpful.

| Original Pidgin word / sentence | XLM-R pieces | Why the split is unhelpful |
|---|---|---|
| [Real example 1] | [Actual pieces] | [Explain using Pidgin spelling or grammar] |
| [Real example 2] | [Actual pieces] | [Explain] |
| [Real example 3] | [Actual pieces] | [Explain] |

## 6. Discussion and conclusion

Explain which tokeniser has the lowest fertility, how vocabulary size affects segmentation, and whether results differ between the two sources. Discuss spelling variation, source/domain differences and the limitations of fertility as a metric. Limit conclusions to this assembled corpus.

## 7. References

- michsethowusu, *English-Cameroon Pidgin Parallel Dataset*, Hugging Face Datasets, CC BY 4.0.
- OPUS, *MT560*, https://opus.nlpl.eu/MT560.php; original paper: https://arxiv.org/abs/2104.00290.
- MCF683 Project and Case Study Handbook, Project 2B.
