# Project 1A — Does this model work here?

## Question

Can a free, ready-made sentiment-analysis pipeline reliably classify customer reviews written in Cameroonian French, English, and code-switched/Pidgin language?

This project evaluates an existing model. **It does not train a new sentiment model.**

## Required dataset

Collect 120 short pieces of customer text, aiming for:

| Language group | Target |
|---|---:|
| Standard French | 40 |
| Standard English | 40 |
| Code-switched or Pidgin | 40 |
| **Total** | **120** |

Possible sources named in the project handbook include online marketplace reviews, public Facebook comments on local businesses, and text written by classmates in their authentic registers.

Before collecting anything from a website, check its terms and access rules. Do not bypass logins, access controls, rate limits or technical restrictions. Do not collect private messages. For participant-written examples, obtain informed consent. Remove names, phone numbers, usernames, order numbers and other identifying details at collection time.

## Annotation

The handbook asks the student and a second annotator to label the same items independently as `positive`, `negative`, or `neutral`, then measure agreement. AI may be used to suggest draft labels or flag ambiguous examples, but AI output must not be described as a second human annotator. Keep each annotator's labels separate until agreement has been calculated. If a second human annotator is unavailable, ask the lecturer how to handle this requirement rather than silently substituting an AI label.

## Model and evaluation

The notebook uses the requested Hugging Face call:

```python
pipeline("sentiment-analysis")
```

The default model is expected to be an English binary sentiment classifier. The notebook records the actual model ID and labels returned at runtime. If it only returns positive/negative labels, neutral examples remain part of the three-class evaluation and cannot be predicted as neutral; this limitation must be reported rather than hidden.

Report **accuracy and macro F1 separately** for French, English, and code-switched/Pidgin. Include sample sizes and a confusion matrix. Inspect every misclassified item and assign a reasoned error category.

## Data file

Copy `data/project_1a_template.csv` to a local file named `project_1a_reviews.csv` and fill it. The populated file is intentionally excluded from Git by the root `.gitignore` until its sharing permissions and anonymisation have been checked.

Expected columns:

- `id`: anonymous row ID
- `text`: review text, with identifying details removed
- `language_group`: `french`, `english`, or `code_switched_pidgin`
- `gold_label`: adjudicated reference label: `positive`, `negative`, or `neutral`
- `annotator_1_label`, `annotator_2_label`: independent labels
- `source_type`: broad source category, not a person's identity
- `consent_or_reuse_basis`: short note on consent or reuse permission

Do not put names, profile links, phone numbers or private message content in this public repository.

## Run

1. Install the pinned packages from the repository root: `pip install -r requirements.txt`.
2. Place your completed CSV beside the notebook at `data/project_1a_reviews.csv` (or update the path cell).
3. Run all notebook cells in order. The first model run may download model files.
4. Review all validation warnings, agreement statistics, group metrics and misclassified examples.
5. Complete `report.md` only after the real dataset has been collected and the notebook has produced real results.

The notebook supports Google Colab and a local Jupyter kernel. In Colab, upload the CSV to the expected path or mount Drive and update the path.

## Deliverables checklist

- [ ] 120 real, eligible, anonymised examples with the target group balance
- [ ] Independent labels from two annotators and agreement statistic
- [ ] Dataset provenance, consent/reuse basis and collection method documented
- [ ] Actual default pipeline model ID and output labels recorded
- [ ] Accuracy and macro F1 for each of the three language groups
- [ ] Results table and confusion matrix
- [ ] Every error inspected and categorised
- [ ] Three particularly informative real failure cases explained
- [ ] One-page founder-facing recommendation completed
- [ ] Ten-minute class demonstration prepared
