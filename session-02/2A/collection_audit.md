# Project 2A — Collection audit (17 December 2026)

## Snapshot inspected

The GitHub CSV was inspected before it was removed from the public repository.

- Total collected rows: **828**
- Columns: `comment_id`, `text`, `language_mix`, `source_basis`
- Source groups represented in the CSV:
  - WALLANG.237: 576
  - Canal 2 International: 81
  - Equinoxe TV supplied Pidgin-news playlist: 77
  - Equinoxe TV official channel: 60
  - CAMER NEWS: 34
- The configured My Media Prime TV, CRTVNEWS237 and Balafon sources did not appear in this CSV snapshot. This means they yielded no rows in this run; it does not establish why they were unavailable.

## Existing automatic label distribution

These are the collector's heuristic labels, **not manually verified language annotations**.

| Collector label | Rows |
|---|---:|
| Mostly French | 151 |
| Mostly English | 223 |
| Mostly Pidgin | 75 |
| Mixed | 246 |
| Needs review | 133 |
| **Total** | **828** |

The 133 review rows must not be forced into a language group automatically. All rows need human annotation under the four handbook labels: Mostly French, Mostly English, Mostly Pidgin and Mixed.

## Issues observed

- The previous detector missed clear Pidgin grammar, especially constructions such as pronoun + `di/dey/don/go`, `wey/way`, and phrases like `na so`.
- The previous detector treated several English-lexified Pidgin comments as Mostly English.
- Short reactions such as “Nice one”, greetings and emoji-only responses do not provide enough evidence for reliable language identification.
- Normalised-text inspection found 16 repeated-text groups. Repetition is not necessarily a collection error: the same viewer phrase may appear on different videos. Keep duplicates unless the analysis plan explicitly requires text-level deduplication.
- WALLANG.237 accounts for about 69.6% of this snapshot, so the corpus is source-imbalanced. The source mix must be stated in the report and must not be presented as representative of Cameroonian social media.
- At least 136 rows include “watching/listening/joining from” style phrases, and 84 contain a “from [place]” pattern. The raw text therefore needs a careful privacy review before it is retained or shared.

## Updated detector

The updated detector is a rule-based suggestion tool with separate Pidgin, French and English evidence, grammar patterns, confidence levels and explanations. It has six unit tests covering Pidgin grammar, French, English, mixed French/Pidgin, ambiguous short text and evidence output. All six tests passed locally.

The detector still requires manual annotation. It is not a trained language identifier and should not be scored as if it were ground truth.

## Data handling

The raw CSV has been removed from the current public branch because it contains user-generated comments with possible names and location disclosures. The collection script now redacts common direct identifiers, but this is not complete anonymisation. Keep the raw working file local and untracked; do not push it to the public repository. Note that deleting a file from the latest commit does not remove it from earlier Git history. The repository history must be cleaned separately if the raw CSV was previously public.

## Next step

Run the improved collector locally, then generate a local review file:

```bash
python collect_comments.py --relabel-existing --out project_2a_comments.csv --review-out project_2a_language_review.csv
```

Review every row, correct the suggested labels manually, remove irrelevant/identifying material, and save the final four-label dataset locally as `project_2a_comments.csv`. Do not run the notebook until all `Needs review` rows have been resolved and the four final labels have been manually checked.
