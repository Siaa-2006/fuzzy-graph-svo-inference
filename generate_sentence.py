# generate_sentence.py

from typing import Dict, Optional

IRREGULAR_VERBS_3SG = {
    "have": "has",
    "do": "does",
    "go": "goes"
}


def is_plural(noun: Optional[str]) -> bool:
    if noun is None:
        return False

    noun = noun.lower()
    if noun.endswith("s") and noun not in {"is", "has"}:
        return True
    return False


def third_person_singular(verb: str) -> str:
    verb = verb.lower()

    if verb in IRREGULAR_VERBS_3SG:
        return IRREGULAR_VERBS_3SG[verb]

    if verb.endswith(("s", "sh", "ch", "x", "z", "o")):
        return verb + "es"

    if len(verb) > 1 and verb.endswith("y") and verb[-2] not in "aeiou":
        return verb[:-1] + "ies"

    return verb + "s"


def object_phrase(noun: Optional[str]) -> str:
    if noun is None:
        return ""

    # A tiny grammar improvement
    if noun in {"letter", "essay", "story", "report", "book", "novel", "magazine", "newspaper"}:
        article = "an" if noun[0].lower() in "aeiou" else "a"
        return f"{article} {noun}"

    return noun


def generate_sentence(roles: Dict[str, Optional[str]]) -> str:
    subject = roles.get("subject")
    verb = roles.get("verb")
    obj = roles.get("object")

    if subject is None and verb is None and obj is None:
        return "Could not generate a sentence from the given words."

    if verb is None:
        return "Could not identify a clear verb, so sentence generation failed."

    if subject is None:
        return f"Could not identify a clear subject for the verb '{verb}'."

    final_verb = verb if is_plural(subject) else third_person_singular(verb)
    subject_phrase = f"the {subject}"

    if obj is not None:
        sentence = f"{subject_phrase.capitalize()} {final_verb} {object_phrase(obj)}."
    else:
        sentence = f"{subject_phrase.capitalize()} {final_verb}."

    return sentence
