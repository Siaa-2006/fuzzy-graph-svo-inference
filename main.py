from load_data import load_dataset
from fuzzy_scores import FuzzyScorer
from structure_search import find_best_structure
from build_graph import build_graph, print_graph, draw_graph
from generate_sentence import generate_sentence
import sys


def normalize_input_words(words):
    if len(words) == 1 and "," in words[0]:
        words = [w.strip() for w in words[0].split(",") if w.strip()]
    return [w.lower().strip() for w in words if w.strip()]


def print_fuzzy_scores(result):
    details = result.get("details")

    print("Fuzzy scores:")
    if not details or result["subject"] is None:
        print("No valid fuzzy structure found.")
        return

    s = result["subject"]
    v = result["verb"]
    o = result["object"]

    print(f"mu_subj({s}) = {details['mu_subj']:.4f}")
    print(f"mu_verb({v}) = {details['mu_verb']:.4f}")
    print(f"mu_obj({o}) = {details['mu_obj']:.4f}")
    print(f"mu_sv({s},{v}) = {details['mu_sv']:.4f}")
    print(f"mu_vo({v},{o}) = {details['mu_vo']:.4f}")
    print(f"total_score = {details['score']:.4f}")


def print_top_candidates(result):
    print("Top candidate structures:")
    candidates = result.get("top_candidates", [])

    if not candidates:
        print("No valid candidates found.")
        return

    for i, cand in enumerate(candidates, start=1):
        print(
            f"{i}. {cand['subject']} / {cand['verb']} / {cand['object']} "
            f"-> score = {cand['score']:.4f}"
        )


def run_pipeline(words):
    words = normalize_input_words(words)

    subj_count, verb_count, obj_count, sv_count, vo_count = load_dataset("data/svo_dataset.csv")
    scorer = FuzzyScorer(subj_count, verb_count, obj_count, sv_count, vo_count)

    result = find_best_structure(words, scorer, top_k=3)

    print("Input words:")
    print(", ".join(words))
    print()

    print_fuzzy_scores(result)
    print()

    print_top_candidates(result)
    print()

    print("Graph:")
    graph = build_graph(result)
    print_graph(graph)
    draw_graph(graph)
    print()


    print("Output sentence:")
    sentence = generate_sentence(result)
    print(sentence)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("python main.py dog eat food")
        print('or: python main.py "dog,eat,food"')
        sys.exit(1)

    input_words = sys.argv[1:]
    run_pipeline(input_words)
