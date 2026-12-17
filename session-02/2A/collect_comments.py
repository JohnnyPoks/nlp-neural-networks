#!/usr/bin/env python3
"""Collect public YouTube comments for MCF683 Project 2A.

Install:
    python -m pip install -r requirements-collector.txt

Run:
    python collect_comments.py
    python collect_comments.py --max-videos-per-source 30 --limit-per-video 500
    python collect_comments.py --source-config sources.json --out project_2a_comments.csv
    python collect_comments.py --dedupe-text

The script enumerates videos from configured YouTube playlists/channel pages with
yt-dlp, then reads public comments with youtube-comment-downloader. Language
labels are heuristic suggestions and must be manually checked.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from typing import Iterable

FIELDS = ["comment_id", "text", "language_mix", "source_basis"]
LANGUAGES = ("Mostly French", "Mostly English", "Mostly Pidgin", "Mixed", "Needs review")

# Common Cameroonian Pidgin forms. These are deliberately weighted more heavily
# than generic English words; still, context and spelling variation can fool them.
PIDGIN_PHRASES = (
    "no be", "e no", "e don", "e dey", "e go", "dem don", "dem dey",
    "una", "wuna", "wetin", "abeg", "wahala", "how far", "na so",
    "na wa", "make una", "make we", "i don", "you sabi", "you no",
    "i no sabi", "di go", "dey", "don", "fit", "sef", "sef sef",
    "pikin", "small time", "troway", "comot", "ashia", "chop",
    "nyanga", "mumu", "oga", "oga at the top", "na", "aswear",
    "asweari", "aswear eh", "una know", "e be like", "e mean say",
    "the thing", "for where", "for here", "for there", "go dey",
    "make e", "i beg", "wetin happen", "which kind",
    "wey", "pipo", "tori", "throwe", "trowe", "troy", "salute",
    "small thing", "onku", "unku", "unko", "di man", "no bi",
    "country wey", "go hear", "i dey", "we dey", "you dey",
    "you go", "them dey", "them don", "e go", "e don", "e no",
    "no di", "di lie", "di waka", "di do", "di happen",
    "way e", "way dem", "way i", "make una", "how una",
    "how wuna", "wuna dey", "una dey", "na only", "na for",
    "go miss", "we go", "na wa", "no get", "get for",
    "as e be", "e be say", "na so", "na only god",
)
PIDGIN_WORDS = {
    "abeg", "wahala", "wetin", "wuna", "una", "sabi", "pikin", "troway",
    "comot", "ashia", "dey", "sef", "chop", "nyanga", "mumu", "oga",
    "na", "don", "fit", "di", "dem", "una", "small", "go", "e",
    "wey", "pipo", "tori", "throwe", "trowe", "troy", "wata",
    "wuna", "onku", "unku", "unko", "wonna", "ashia", "sef",
}
FRENCH_WORDS = {
    "je", "tu", "il", "elle", "nous", "vous", "ils", "elles", "est", "suis",
    "sont", "pas", "avec", "pour", "dans", "mais", "donc", "que", "qui",
    "quoi", "comment", "merci", "bonjour", "bonsoir", "très", "tres",
    "c'est", "ça", "ca", "les", "des", "une", "un", "le", "la", "du",
    "mon", "ma", "mes", "votre", "nous", "fait", "faire", "avoir", "être",
    "etre", "même", "meme", "aussi", "bien", "vraiment", "cameroun",
}
ENGLISH_WORDS = {
    "the", "is", "are", "was", "were", "you", "your", "they", "them",
    "this", "that", "with", "for", "from", "have", "has", "had", "what",
    "when", "where", "why", "how", "good", "great", "please", "thanks",
    "thank", "hello", "because", "but", "and", "not", "don't", "can't",
    "will", "would", "should", "people", "government", "news", "today",
}
FRENCH_ACCENTS = re.compile(r"[àâçéèêëîïôùûüÿœæ]", re.I)
WORD_RE = re.compile(r"[a-zà-ÿ']+", re.I)


def normalise_text(value: str) -> str:
    value = (value or "").replace("\u200b", " ")
    return re.sub(r"\s+", " ", value).strip()


def detect_language_mix(text: str) -> tuple[str, str]:
    """Suggest a language group using Cameroonian Pidgin-aware heuristics.

    This is intentionally a first-pass detector. It cannot reliably distinguish
    every short English/Pidgin utterance or all forms of Camfranglais.
    """
    low = normalise_text(text).casefold()
    words = WORD_RE.findall(low)
    if len(words) < 2:
        return "Needs review", "Too little text for a reliable language guess"

    pidgin_phrase_hits = sum(
        1 for phrase in PIDGIN_PHRASES
        if re.search(rf"(?<!\\w){re.escape(phrase)}(?!\\w)", low)
    )
    pidgin_word_hits = sum(1 for word in words if word in PIDGIN_WORDS)
    fr_hits = sum(1 for word in words if word in FRENCH_WORDS)
    en_hits = sum(1 for word in words if word in ENGLISH_WORDS)
    accent_bonus = 2 if FRENCH_ACCENTS.search(low) else 0

    pidgin_score = pidgin_phrase_hits * 3 + pidgin_word_hits * 1.5
    french_score = fr_hits + accent_bonus
    english_score = en_hits

    # Pidgin is English-lexified, so ordinary English words alone should not
    # turn a Pidgin comment into "Mixed". Require clear French evidence for
    # French/Pidgin mixing; otherwise strong Pidgin constructions take priority.
    if pidgin_phrase_hits >= 1 or pidgin_score >= 4:
        if french_score >= 3:
            return "Mixed", "Clear Pidgin and French markers occur together"
        if pidgin_phrase_hits >= 2 or pidgin_score >= 5:
            return "Mostly Pidgin", "Cameroonian Pidgin constructions dominate"
        if english_score >= 3 and len(words) >= 8:
            return "Mostly Pidgin", "Pidgin markers occur in an English-lexified sentence"
        return "Mostly Pidgin", "Cameroonian Pidgin markers detected"

    # For comments without Pidgin markers, use French and English evidence.
    if french_score >= 2 and english_score >= 2:
        return "Mixed", "French and English markers occur together"
    if french_score > english_score and french_score >= 2:
        return "Mostly French", "French vocabulary/orthography markers dominate"
    if english_score >= 2:
        return "Mostly English", "English vocabulary markers dominate"
    if french_score >= 2:
        return "Mostly French", "French vocabulary/orthography markers dominate"
    return "Needs review", "Language signals are weak or ambiguous"

