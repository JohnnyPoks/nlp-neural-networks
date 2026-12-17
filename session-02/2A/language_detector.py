"""Heuristic language-mix suggestions for Cameroonian comments.

This is a review aid, not a trained language-identification model.
"""
from __future__ import annotations

import re
import unicodedata

WORD_RE = re.compile(r"[a-zà-ÿ']+", re.I)
FRENCH_ACCENTS = re.compile(r"[àâçéèêëîïôùûüÿœæ]", re.I)

PIDGIN_PHRASES = (
    "no be", "no bi", "e no", "e don", "e dey", "e go", "e be say",
    "e be like", "dem don", "dem dey", "una dey", "wuna dey", "wonna dey",
    "how una", "how wuna", "how wonna", "make una", "make wuna", "make we",
    "i don", "you sabi", "you no", "i no sabi", "na so", "na wa", "na only",
    "na for", "na him", "na em", "na e", "no get", "go dey", "i dey",
    "we dey", "you dey", "them dey", "them don", "di lie", "di waka",
    "di happen", "di do", "no di", "way e", "way dem", "way i",
    "country wey", "e mean say", "as e be", "aswear eh", "holam tight",
    "holdam tight", "wuna ashia", "una ashia", "small thing", "small time",
    "which kind", "wetin happen", "for where", "for here", "for there",
)
PIDGIN_WORDS = {
    "abeg", "wahala", "wetin", "wuna", "wonna", "wena", "wunna", "una",
    "sabi", "pikin", "troway", "trowey", "trowe", "throwe", "throway",
    "comot", "ashia", "dey", "sef", "chop", "nyanga", "mumu", "oga",
    "don", "fit", "wey", "pipo", "pipol", "tori", "wata", "onku", "unku",
    "unko", "massa", "palava", "palaver", "aswear", "asweh", "tif", "tief",
    "mboko", "njoh", "kolo", "bendskin", "njangi", "djangui",
}
PIDGIN_GRAMMAR = (
    re.compile(r"\b(?:i|you|we|dem|them|una|wuna|wonna|wena|e)\s+(?:dey|di|don|go|no|fit|sabi)\b"),
    re.compile(r"\b(?:di|dey)\s+(?:go|come|lie|waka|work|happen|talk|do|try|wait|watch|see|say|play|cry|laugh|make|bring|take|call|look|burn|role|roll)\b"),
    re.compile(r"\b(?:na|wey|way)\s+(?:so|only|for|him|em|e|the|di|that|wetin|tori|man|woman)\b"),
    re.compile(r"\b(?:way|wey)\s+(?:e|dem|i|you|them|the|di)\b"),
)
FRENCH_PHRASES = (
    "le service", "la vie", "les gens", "c'est", "il faut", "je suis",
    "je ne", "je n'", "ça va", "ca va", "mon frère", "ma soeur",
    "bonne journée", "pourquoi", "aujourd'hui", "en tout cas",
)
FRENCH_WORDS = {
    "je", "tu", "il", "elle", "nous", "vous", "ils", "elles", "est",
    "suis", "sont", "pas", "avec", "pour", "dans", "mais", "donc",
    "quoi", "comment", "merci", "bonjour", "bonsoir", "très", "tres",
    "ça", "ca", "les", "des", "une", "un", "le", "la", "du", "mon",
    "ma", "mes", "votre", "fait", "faire", "avoir", "être", "etre",
    "même", "meme", "aussi", "bien", "vraiment", "qui", "que", "ce",
    "cette", "ces", "chez", "leur", "leurs", "tout", "tous", "comme",
    "plus", "cameroun", "pourquoi", "parce", "quand", "alors", "voilà",
    "voila", "bonne", "monde",
}
ENGLISH_WORDS = {
    "the", "is", "are", "was", "were", "you", "your", "they", "them",
    "this", "that", "with", "for", "from", "have", "has", "had", "what",
    "when", "where", "why", "how", "good", "great", "please", "thanks",
    "thank", "hello", "because", "but", "and", "not", "don't", "can't",
    "will", "would", "should", "people", "government", "news", "today",
    "my", "his", "her", "their", "our", "we", "he", "she", "it", "can",
    "could", "all", "some", "very", "much", "more", "one", "two", "keep",
    "job", "love", "painful", "child", "children", "may", "soul", "rest",
    "peace", "welcome", "ambassador", "watching",
}

def normalise_for_detection(text: str) -> str:
    text = unicodedata.normalize("NFKC", str(text or "")).casefold()
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[\U00010000-\U0010ffff]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def analyse_language_mix(text: str) -> dict:
    low = normalise_for_detection(text)
    words = WORD_RE.findall(low)
    if len(words) < 2:
        return {"label": "Needs review", "confidence": "low",
                "reason": "Too little text for a reliable language guess.",
                "pidgin_score": 0, "french_score": 0, "english_score": 0,
                "pidgin_evidence": [], "french_evidence": [], "english_evidence": []}

    phrase_hits = [p for p in PIDGIN_PHRASES if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", low)]
    grammar_hits = [p.pattern for p in PIDGIN_GRAMMAR if p.search(low)]
    pidgin_word_hits = [w for w in words if w in PIDGIN_WORDS]
    french_hits = [w for w in words if w in FRENCH_WORDS]
    french_phrase_hits = [p for p in FRENCH_PHRASES if p in low]
    english_hits = [w for w in words if w in ENGLISH_WORDS]

    pidgin_score = len(phrase_hits) * 3 + len(grammar_hits) * 3 + len(set(pidgin_word_hits))
    french_score = len(set(french_hits)) + len(french_phrase_hits) * 3 + (2 if FRENCH_ACCENTS.search(low) else 0)
    english_score = len(set(english_hits))
    strong_pidgin = bool(grammar_hits) or bool(phrase_hits) or len(set(pidgin_word_hits)) >= 2
    clear_french = french_score >= 3
    clear_english = english_score >= 3

    if strong_pidgin and clear_french:
        label, confidence, reason = "Mixed", "medium", "Pidgin constructions and clear French markers occur together."
    elif strong_pidgin and len(set(pidgin_word_hits)) >= 2 and clear_english and not grammar_hits:
        label, confidence, reason = "Mixed", "medium", "Pidgin vocabulary is mixed with substantial standard-English wording."
    elif strong_pidgin:
        label = "Mostly Pidgin"
        confidence = "high" if grammar_hits or len(phrase_hits) >= 2 else "medium"
        reason = "Cameroonian Pidgin vocabulary or grammar was detected."
    elif clear_french and clear_english:
        label, confidence, reason = "Mixed", "medium", "French and English markers occur together."
    elif french_score > english_score and french_score >= 2:
        label, confidence, reason = "Mostly French", "medium", "French vocabulary and/or orthography markers dominate."
    elif english_score > french_score and english_score >= 2:
        label, confidence, reason = "Mostly English", "medium", "Standard-English markers dominate and no strong Pidgin construction was found."
    else:
        label, confidence, reason = "Needs review", "low", "The comment is short or has weak/overlapping language signals."

    return {
        "label": label, "confidence": confidence, "reason": reason,
        "pidgin_score": pidgin_score, "french_score": french_score,
        "english_score": english_score,
        "pidgin_evidence": sorted(set(phrase_hits + pidgin_word_hits + grammar_hits)),
        "french_evidence": sorted(set(french_hits + french_phrase_hits)),
        "english_evidence": sorted(set(english_hits)),
    }

def detect_language_mix(text: str) -> tuple[str, str]:
    result = analyse_language_mix(text)
    return result["label"], result["reason"]
