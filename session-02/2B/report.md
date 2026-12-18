# Project 2B — A Tokeniser for Cameroonian Pidgin

**Course:** MCF683 — NLP for Neural Networks  
**Language:** Cameroonian Pidgin English  
**Team members:** [Add names]  
**Date:** [Add date]

## 1. Objective

Build a corpus of 2,000 Cameroonian Pidgin text samples, train BPE tokenisers with requested vocabulary sizes of 1,000, 4,000 and 8,000, and compare their fertility with the standard multilingual XLM-R tokeniser.

## 2. Dataset

The corpus contains 2,000 unique samples from two sources.

| Source | Samples |
|---|---:|
| Project 2A YouTube Pidgin comments (`project_2a_youtube`) | 943 |
| Hugging Face OPUS MT560 Pidgin (`opus_mt560_huggingface`) | 1,057 |
| **Total** | **2,000** |

The notebook loads the Project 2A CSV from the team's GitHub repository and selects comments labelled Pidgin. It also loads the [English–Cameroon Pidgin Parallel Dataset](https://huggingface.co/datasets/michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560), derived from [OPUS MT560](https://opus.nlpl.eu/MT560.php), and uses only its `wes` Pidgin column. Project 2A comments are split at clear sentence boundaries where possible. Whitespace is normalised and duplicates are removed using case-insensitive matching. The final CSV contains only `text` and `source`.

The corpus was divided into 1,600 training samples and 400 held-out samples. The split was stratified by source and used random seed 42.

**Limitations:** OPUS MT560 contains translated parallel text rather than spontaneous conversation and may be domain-skewed. The YouTube comments come from a limited set of channels and commenters. The Project 2A collection did not document a consent process, and comments were not anonymised at collection. The two sources also differ in style and spelling. These limitations should be considered when interpreting the results.

## 3. Method

The BPE tokenisers were trained on the training split only. Fertility was measured on the held-out split using XLM-R (`FacebookAI/xlm-roberta-base`) as the standard multilingual baseline.

Fertility was calculated as:

`Fertility = total number of tokens / total number of whitespace-separated words`

A lower score means fewer subword tokens per whitespace-separated word. It does not, by itself, measure semantic quality or language understanding.

The requested BPE vocabulary sizes were 1,000, 4,000 and 8,000. The actual sizes achieved were 1,000, 3,488 and 3,488 respectively. The 4,000 and 8,000 settings reached the same maximum vocabulary size on this training corpus, so they produced the same fertility results. XLM-R has a vocabulary size of 250,002.

## 4. Results

### Dataset split

| Partition | Samples |
|---|---:|
| Training | 1,600 |
| Held-out test | 400 |
| **Total** | **2,000** |

### Fertility comparison

| Tokeniser | Actual vocabulary size | Tokens | Words | Fertility |
|---|---:|---:|---:|---:|
| Cameroon Pidgin BPE (requested 1,000) | 1,000 | 10,766 | 7,031 | 1.5312 |
| Cameroon Pidgin BPE (requested 4,000) | 3,488 | 8,332 | 7,031 | 1.1850 |
| Cameroon Pidgin BPE (requested 8,000) | 3,488 | 8,332 | 7,031 | 1.1850 |
| XLM-R | 250,002 | 8,816 | 7,031 | 1.2539 |

### Fertility by source

| Tokeniser | OPUS MT560 fertility | Project 2A YouTube fertility |
|---|---:|---:|
| Cameroon Pidgin BPE (1,000) | 1.3688 | 1.8694 |
| Cameroon Pidgin BPE (4,000) | 1.0962 | 1.3700 |
| Cameroon Pidgin BPE (8,000) | 1.0962 | 1.3700 |
| XLM-R | 1.1914 | 1.3840 |

The 4,000 and 8,000 requested BPE settings achieved the lowest overall fertility (1.1850), below XLM-R (1.2539). The 1,000-vocabulary BPE had the highest overall fertility (1.5312). Increasing the BPE vocabulary from 1,000 to the maximum achieved size reduced the number of subword pieces per word.

The source-level results show a difference between the two parts of the corpus. All tokenisers had higher fertility on the YouTube comments than on the OPUS samples. For example, the 4,000-request BPE scored 1.3700 on YouTube and 1.0962 on OPUS. This may reflect differences in spelling, vocabulary and writing style between the sources; the experiment does not establish the cause.

## 5. Tokenisation examples and failure analysis

The notebook identified frequent Pidgin words that XLM-R split into multiple pieces. Three examples are shown below.

| Pidgin word | XLM-R pieces | Why the split may be unhelpful |
|---|---|---|
| `weh` | `▁we` + `h` | The common Pidgin form is divided into a familiar-looking fragment and a single letter, rather than being kept as one lexical item. |
| `dey` | `▁de` + `y` | The split does not correspond to a useful boundary in this Pidgin form; the final letter is separated from the word. |
| `pikin` | `▁pik` + `in` | The word meaning “child” is divided into pieces that do not represent its meaning or a clear grammatical boundary. |

These are observed segmentation examples from the held-out data, not proof that every multi-piece split is wrong. A fluent Cameroonian Pidgin speaker should validate the linguistic interpretation before these are treated as confirmed language-specific failures.

The fragmentation output also included forms such as `wey`, `wonna`, `wuna`, `pipul` and `kontri`. Their segmentation can be inspected in the notebook's `xlmr_fragmentation_candidates.csv` output.

## 6. Discussion and conclusion

The experiment shows that a BPE tokeniser trained on this assembled Cameroonian Pidgin corpus can achieve lower fertility than XLM-R on the held-out samples. The largest BPE vocabulary actually achieved (3,488) gave a fertility of 1.1850, compared with 1.2539 for XLM-R. The 1,000-vocabulary BPE performed less well, with a fertility of 1.5312.

The requested 8,000 vocabulary was not achieved: the trainer produced 3,488 entries, the same as the 4,000 setting. Therefore, this experiment does not provide a comparison between genuinely different 4,000- and 8,000-entry tokenisers. The equal results for those two settings are a consequence of the same actual vocabulary size.

The YouTube portion was harder to tokenise than the OPUS portion for all four tokeniser configurations. A likely explanation is that the sources contain different kinds of text and spelling practices, but further analysis would be needed to confirm this. The observed XLM-R splits of words such as `weh`, `dey` and `pikin` illustrate how a multilingual tokeniser can divide familiar Pidgin forms into fragments that are not useful linguistic units. These interpretations still need confirmation from a fluent speaker.

Overall, the results apply to this 2,000-sample corpus only. The source mix, translated nature of the OPUS data, limited YouTube collection, spelling variation and lack of documented consent/anonymisation all limit how far the findings can be generalised. Fertility is useful for comparing segmentation, but it does not show whether a tokeniser understands Pidgin or performs well in a downstream task.

## 7. References

- michsethowusu, *English-Cameroon Pidgin Parallel Dataset*, Hugging Face Datasets, CC BY 4.0.
- OPUS, *MT560*, https://opus.nlpl.eu/MT560.php; original paper: https://arxiv.org/abs/2104.00290.
- MCF683 Project and Case Study Handbook, Project 2B.
