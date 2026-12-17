"""Rule-based language-mix suggestions for Cameroonian social media comments.

The rules support annotation; they do not replace human review.
"""
from __future__ import annotations

import re
import unicodedata

WORD_RE = re.compile(r"[a-zà-ÿ']+", re.I)

PIDGIN_PHRASES = (
    "no be", "no bi", "e no", "e don", "e dey", "e go", "e be say",
    "dem don", "dem dey", "una dey", "wuna dey", "how una", "how wuna",
    "make una", "make wuna", "make we", "i don", "you sabi", "i no sabi",
    "na so", "na wa", "na only", "na for", "na him", "na em", "no get",
    "go dey", "i dey", "we dey", "you dey", "them dey", "them don",
    "di lie", "di waka", "di happen", "di do", "no di", "way e", "wey e",
    "country wey", "e mean say", "as e be", "wuna ashia", "una ashia",
    "wetin happen", "for where", "small tin", "small thing", "holam tight",
    "holdam tight", "troway salute", "trowey salute", "throwe salute",
    "i trowey", "i troway", "cam good", "came good",
)
PIDGIN_WORDS = {
    "abeg", "wahala", "wetin", "wuna", "wonna", "wena", "wunna", "una",
    "sabi", "pikin", "troway", "trowey", "trowe", "throwe", "throway",
    "comot", "ashia", "dey", "sef", "chop", "nyanga", "mumu", "oga",
    "wey", "pipo", "pipol", "tori", "wata", "onku", "unku", "unko",
    "massa", "palava", "palaver", "aswear", "asweh", "tif", "tief",
    "mboko", "njoh", "kolo", "bendskin", "njangi", "djangui", "holam",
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
    "plus", "pourquoi", "parce", "quand", "alors", "voilà", "voila",
    "bonne", "journée", "aujourd'hui", "peuple", "gouvernement",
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
    "peace", "welcome", "watching", "application", "work", "because",
}
ENGLISH_CLAUSE_MARKERS = (
    "i think", "i agree", "i believe", "you should", "people should",
    "we need", "there is", "there are", "this is", "that is",
    "thank you for", "please try", "how do we", "i sincerely",
    "i appreciate", "it is a pity", "in my opinion",
)
FRENCH_ACCENTS = re.compile(r"[àâçéèêëîïôùûüÿœæ]", re.I)


def normalise_for_detection(text: str) -> str:
    text = unicodedata.normalize("NFKC", str(text or "")).casefold()
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[\U00010000-\U0010ffff]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def analyse_language_mix(text: str) -> dict:
    low = normalise_for_detection(text)
    words = WORD_RE.findall(low)
    unique_words = set(words)

    phrase_hits = [p for p in PIDGIN_PHRASES if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", low)]
    grammar_hits = [p.pattern for p in PIDGIN_GRAMMAR if p.search(low)]
    pidgin_word_hits = sorted(unique_words & PIDGIN_WORDS)
    french_hits = sorted(unique_words & FRENCH_WORDS)
    french_phrase_hits = [p for p in FRENCH_PHRASES if p in low]
    english_hits = sorted(unique_words & ENGLISH_WORDS)
    english_clause_hits = [p for p in ENGLISH_CLAUSE_MARKERS if p in low]

    pidgin_score = len(phrase_hits) * 3 + len(grammar_hits) * 3 + len(pidgin_word_hits)
    french_score = len(french_hits) + len(french_phrase_hits) * 3 + (2 if FRENCH_ACCENTS.search(low) else 0)
    english_score = len(english_hits)

    strong_pidgin = bool(grammar_hits or phrase_hits) or len(pidgin_word_hits) >= 2
    clear_french = french_score >= 3
    clear_english = english_score >= 3

    if strong_pidgin and clear_french:
        label = "Mixed"
        reason = "Distinct Pidgin and French signals occur together."
    elif strong_pidgin and clear_english and len(english_clause_hits) >= 2:
        label = "Mixed"
        reason = "Pidgin constructions occur alongside a recognisable standard-English clause."
    elif strong_pidgin:
        label = "Mostly Pidgin"
        reason = "Cameroonian Pidgin vocabulary or grammar dominates the comment."
    elif clear_french and clear_english:
        label = "Mixed"
        reason = "French and standard-English signals occur together."
    elif french_score > english_score and french_score >= 2:
        label = "Mostly French"
        reason = "French vocabulary and/or orthography dominate."
    elif english_score >= 2:
        label = "Mostly English"
        reason = "Standard-English wording dominates and no strong Pidgin construction was found."
    elif FRENCH_ACCENTS.search(low) and french_score:
        label = "Mostly French"
        reason = "French orthography and vocabulary were detected."
    elif re.search(r"\b(?:na|dey|di|wey|wuna|una|abeg|wetin|tori|ashia)\b", low):
        label = "Mostly Pidgin"
        reason = "A recognisable Cameroonian Pidgin marker was found."
    else:
        # The project requires four buckets. For very short comments, use the
        # clearest surface-language cue rather than creating a fifth category.
        label = "Mostly English"
        reason = "Short or ambiguous wording; assigned to the closest surface-language group."

    confidence = "high" if (strong_pidgin or clear_french or english_score >= 4) else "low"
    return {
        "label": label,
        "confidence": confidence,
        "reason": reason,
        "pidgin_score": pidgin_score,
        "french_score": french_score,
        "english_score": english_score,
        "pidgin_evidence": sorted(set(phrase_hits + pidgin_word_hits + grammar_hits)),
        "french_evidence": sorted(set(french_hits + french_phrase_hits)),
        "english_evidence": sorted(set(english_hits + english_clause_hits)),
    }


def detect_language_mix(text: str) -> tuple[str, str]:
    result = analyse_language_mix(text)
    return result["label"], result["reason"]
