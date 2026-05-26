# classify_words.py

from typing import List, Dict, Optional

# Small verb lexicon for the quick, doable version
KNOWN_VERBS = {
    "eat", "drink", "play", "read", "write", "watch", "like", "love",
    "kick", "throw", "open", "close", "carry", "push", "pull", "build",
    "make", "use", "see", "find", "take", "hold", "buy", "sell", "drive",
    "ride", "sing", "draw", "cook", "wash", "clean", "learn", "teach"
}

# Words that are often human-like subjects
HUMAN_NOUNS = {
    "boy", "girl", "man", "woman", "child", "student", "teacher",
    "doctor", "player", "person", "farmer", "chef", "driver"
}


def is_likely_verb(word: str) -> bool:
    word = word.lower().strip()
    return word in KNOWN_VERBS


def choose_verb(words: List[str]) -> Optional[str]:
    for word in words:
        if is_likely_verb(word):
            return word.lower()
    return None


def choose_nouns(words: List[str], verb: Optional[str]) -> List[str]:
    nouns = []
    for word in words:
        w = word.lower().strip()
        if w != verb:
            nouns.append(w)
    return nouns


def choose_subject_and_object(nouns: List[str]) -> Dict[str, Optional[str]]:
    if not nouns:
        return {"subject": None, "object": None}

    if len(nouns) == 1:
        return {"subject": nouns[0], "object": None}

    # Heuristic:
    # Prefer a human noun as subject if present, else first noun
    subject = None
    for noun in nouns:
        if noun in HUMAN_NOUNS:
            subject = noun
            break

    if subject is None:
        subject = nouns[0]

    # Object = first noun that is not subject
    obj = None
    for noun in nouns:
        if noun != subject:
            obj = noun
            break

    return {"subject": subject, "object": obj}


def infer_roles(words: List[str]) -> Dict[str, Optional[str]]:
    cleaned = [w.lower().strip() for w in words if w.strip()]

    verb = choose_verb(cleaned)
    nouns = choose_nouns(cleaned, verb)
    role_info = choose_subject_and_object(nouns)

    return {
        "subject": role_info["subject"],
        "verb": verb,
        "object": role_info["object"]
    }
