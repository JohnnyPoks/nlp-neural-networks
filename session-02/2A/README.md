# Project 2A — Cleaning Code-Switched Cameroonian Social Media Text

This project collects public YouTube comments, then cleans and tokenises them to compare vocabulary coverage across language groups.

## Project files

- [Collector script](collect_comments.py)
- [Language detector](language_detector.py)
- [Detector tests](test_language_detector.py)
- [Source configuration](sources.json)
- [Collector requirements](requirements-collector.txt)
- [Notebook](notebook.ipynb)
- [Report](report.md)

## Collect comments

Run these commands from this folder:

\`\`\`bash
python -m pip install -r requirements-collector.txt
python collect_comments.py
\`\`\`

The default configuration includes the supplied Equinoxe TV Pidgin-news playlist, WALLANG.237, and other Cameroonian media channels. Edit \`sources.json\` to add or remove playlists, channel video pages, or individual video URLs.

The collector uses yt-dlp to list videos and youtube-comment-downloader to read comments. It does not download video files. The default sort is recent comments. Some sources or videos may be unavailable, have comments disabled, or return no comments.

Useful options:

\`\`\`bash
python collect_comments.py --max-videos-per-source 60 --limit-per-video 500
python collect_comments.py --dedupe-text
python collect_comments.py --replace
python collect_comments.py --relabel-existing
\`\`\`

By default, identical text can appear under different videos, but an already-seen comment ID is not appended twice. Use \`--dedupe-text\` to skip repeated text across videos. The default run appends to the existing CSV. Use \`--replace\` only when you intentionally want a fresh collection.

To generate a separate language-review file from the existing CSV:

\`\`\`bash
python collect_comments.py --relabel-existing --out project_2a_comments.csv --review-out project_2a_language_review.csv
\`\`\`

The review file includes the previous label, new suggestion, confidence, reason and source. It is a local working file; inspect it manually rather than accepting every suggestion automatically.

## Language detection

The detector now uses separate evidence for:
- Cameroonian Pidgin vocabulary and spelling variants.
- Pidgin grammar patterns such as pronoun + \`dey/di/don/go/no\`, and constructions such as \`na so\`, \`wey\`, and \`way e\`.
- French vocabulary, accents and common phrases.
- Standard-English vocabulary.

The result is still a heuristic suggestion, not a trained language-identification model. Short comments, greetings, names, borrowed words and Camfranglais can remain ambiguous. The labels \`Mostly French\`, \`Mostly English\`, \`Mostly Pidgin\`, \`Mixed\`, and \`Needs review\` are collection-stage suggestions. Manually assign the final four handbook groups before running the notebook.

Run the detector tests with:

\`\`\`bash
python -m unittest test_language_detector.py
\`\`\`

## CSV columns

- \`comment_id\`: hashed comment identifier; no author account fields are saved.
- \`text\`: comment text after basic identifier redaction.
- \`language_mix\`: heuristic suggestion.
- \`source_basis\`: platform, configured source, video title and public video URL.

The redaction function removes common emails, phone numbers, URLs, handles, name-introduction phrases and explicit “watching from” location phrases. It is not perfect anonymisation. Review every row for names, addresses, locations and other identifying details before analysis. Do not put raw identifiable comments in a public repository.

## Collection notes

- Increase limits gradually. YouTube may return fewer comments than requested.
- Only publicly accessible comments are collected. The script does not bypass sign-in, disabled comments, CAPTCHAs or other access controls.
- The source mix is not representative of all Cameroonian social media.
- Keep the working dataset local if it contains text that could identify commenters. For a public repository, share the collection recipe and aggregate findings instead of republishing raw comments.

## Next step

Collect, review and anonymise the comments, manually assign the four required language groups, then run the notebook. The notebook's 100-comment held-out split is applied after the dataset review.


## Latest collection audit

See [collection audit](collection_audit.md) for the inspected 828-row snapshot, source distribution, automatic-label counts and issues found. The raw comments CSV is intentionally kept out of this public repository. Run the collector locally to rebuild it, then manually review and annotate the comments before running the notebook.
