# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project collects public YouTube comments, then cleans and tokenises them to compare vocabulary coverage across language groups.

## Project files

- [Collector script](collect_comments.py)
- [Source configuration](sources.json)
- [Collector requirements](requirements-collector.txt)
- [Notebook](notebook.ipynb)
- [Dataset](project_2a_comments.csv)
- [Report](report.md)

## Collect comments

Run these commands from this folder:

\`\`\`bash
python -m pip install -r requirements-collector.txt
python collect_comments.py
\`\`\`

The default configuration includes the Equinoxe TV Pidgin-news playlist supplied for this project, the WALLANG.237 source used in Project 1A, and several Cameroonian media YouTube channels. Edit \`sources.json\` to add or remove playlists, channel video pages, or individual video URLs.

The script uses yt-dlp to list videos from each configured playlist/channel page and youtube-comment-downloader to read publicly available comments. It does not download video files. Some videos may have comments disabled, unavailable, or limited; those are reported and skipped.

Useful options:

\`\`\`bash
python collect_comments.py --max-videos-per-source 60 --limit-per-video 500
python collect_comments.py --dedupe-text
python collect_comments.py --replace
\`\`\`

By default, identical comment text is allowed across videos, but duplicate comment IDs are not appended when a previous CSV is present. Use \`--dedupe-text\` to remove repeated text across videos. The default run appends to the existing CSV.

## CSV columns

- \`comment_id\`: anonymised hash identifier based on the YouTube comment ID and video.
- \`text\`: comment text only; author names and profile details are not collected.
- \`language_mix\`: heuristic suggestion — Mostly French, Mostly English, Mostly Pidgin, Mixed, or Needs review.
- \`source_basis\`: platform, configured source, video title and public video URL.

The language detector uses Cameroonian Pidgin expressions and vocabulary alongside French and English markers. It is a first-pass helper, not a trained language-identification model. Pidgin spellings vary, short comments are ambiguous, and French/English/Pidgin can overlap. Manually review and correct every label before using the dataset. The handbook's four final groups are Mostly French, Mostly English, Mostly Pidgin and Mixed; move unresolved rows to a review queue rather than forcing a label.

## Collection notes

- Collection may take time because the script checks many videos and pauses between them.
- Increase the limits gradually. A higher limit does not guarantee that YouTube will return that many comments.
- Only public comments accessible through the library are collected. The script does not bypass sign-in, age restrictions, disabled comments, CAPTCHAs or access controls.
- Keep the dataset for the stated academic purpose, anonymise text where needed, and avoid publishing personal details.
- The source mix is not representative of all Cameroonian social media. Record the actual sources and counts after collection.

## Next step

After collection, inspect the language suggestions, remove irrelevant or identifying text, manually assign the four required groups, and then run the notebook. The notebook's 500-comment target and 100-comment held-out evaluation split are applied after this review stage.
