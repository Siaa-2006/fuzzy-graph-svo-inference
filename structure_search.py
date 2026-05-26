import itertools


def find_best_structure(words, scorer, top_k=3):
    best_result = None
    best_score = float("-inf")

    candidates = []

    # Generate all possible SVO combinations
    for s, v, o in itertools.permutations(words, 3):

        # Get detailed fuzzy scores from scorer
        details = scorer.score_structure(s, v, o)
        score = details["score"]

        # Store candidate
        candidate = {
            "subject": s,
            "verb": v,
            "object": o,
            "score": score,
            "details": details
        }

        candidates.append(candidate)

        # Track best
        if score > best_score:
            best_score = score
            best_result = candidate

    # Sort candidates (for Top-K display)
    candidates = sorted(candidates, key=lambda x: x["score"], reverse=True)

    # Store top candidates inside best result
    if best_result:
        best_result["top_candidates"] = candidates[:top_k]

    return best_result
