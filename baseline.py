def heuristic_baseline(words, scorer):
    words = [w.lower().strip() for w in words if w.strip()]

    if len(words) < 3:
        return {
            "subject": None,
            "verb": None,
            "object": None,
            "score": 0.0,
            "details": {}
        }

    # Greedy baseline:
    # choose the role using only individual role probabilities,
    # not global pairwise optimization.

    def role_score(word, role):
        best = None
        best_score = float("-inf")

        for s in words:
            for v in words:
                for o in words:
                    if len({s, v, o}) < 3:
                        continue

                    details = scorer.score_structure(s, v, o)

                    if role == "subject" and s == word:
                        score = details["mu_subj"]
                    elif role == "verb" and v == word:
                        score = details["mu_verb"]
                    elif role == "object" and o == word:
                        score = details["mu_obj"]
                    else:
                        continue

                    if score > best_score:
                        best_score = score
                        best = score

        return best if best is not None else 0.0

    verb = max(words, key=lambda w: role_score(w, "verb"))
    remaining = [w for w in words if w != verb]

    subject = max(remaining, key=lambda w: role_score(w, "subject"))
    remaining = [w for w in remaining if w != subject]

    obj = max(remaining, key=lambda w: role_score(w, "object"))

    details = scorer.score_structure(subject, verb, obj)

    return {
        "subject": subject,
        "verb": verb,
        "object": obj,
        "score": details["score"],
        "details": details
    }
