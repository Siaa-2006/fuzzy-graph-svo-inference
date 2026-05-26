import random
import pandas as pd

from load_data import load_dataset
from fuzzy_scores import FuzzyScorer
from structure_search import find_best_structure
from baseline import heuristic_baseline


def compute_metrics(predictions, gold_rows):
    total = len(gold_rows)
    correct_subject = 0
    correct_verb = 0
    correct_object = 0
    correct_exact = 0

    failed_cases = []

    for pred, gold in zip(predictions, gold_rows):
        gold_subject, gold_verb, gold_object, words = gold

        pred_subject = pred["subject"]
        pred_verb = pred["verb"]
        pred_object = pred["object"]

        if pred_subject == gold_subject:
            correct_subject += 1
        if pred_verb == gold_verb:
            correct_verb += 1
        if pred_object == gold_object:
            correct_object += 1
        if (
            pred_subject == gold_subject
            and pred_verb == gold_verb
            and pred_object == gold_object
        ):
            correct_exact += 1
        else:
            failed_cases.append({
                "input_words": words,
                "gold": (gold_subject, gold_verb, gold_object),
                "pred": (pred_subject, pred_verb, pred_object),
                "score": pred.get("score", 0.0)
            })

    return {
        "subject_acc": correct_subject / total if total else 0.0,
        "verb_acc": correct_verb / total if total else 0.0,
        "object_acc": correct_object / total if total else 0.0,
        "exact_acc": correct_exact / total if total else 0.0,
        "failed_cases": failed_cases
    }


def sample_distractors(df, gold_subject, gold_verb, gold_object, n_distractors=2):
    all_words = set(df["subject"]).union(set(df["verb"])).union(set(df["object"]))
    forbidden = {gold_subject, gold_verb, gold_object}
    candidates = list(all_words - forbidden)

    if len(candidates) < n_distractors:
        return candidates

    return random.sample(candidates, n_distractors)


def evaluate_system(csv_path="data/svo_dataset.csv", random_state=42, n_distractors=2):
    random.seed(random_state)
    df = pd.read_csv(csv_path)

    # structured split: unseen triples in test
    unique_triples = df.drop_duplicates().sample(frac=1, random_state=random_state).reset_index(drop=True)

    split_idx = int(0.7 * len(unique_triples))
    train_triples = unique_triples.iloc[:split_idx]
    test_triples = unique_triples.iloc[split_idx:]

    train_df = df.merge(train_triples, on=["subject", "verb", "object"], how="inner")
    test_df = test_triples.copy()

    train_path = "data/train_dataset.csv"
    test_path = "data/test_dataset.csv"

    train_df.to_csv(train_path, index=False)
    test_df.to_csv(test_path, index=False)

    subj_count, verb_count, obj_count, sv_count, vo_count = load_dataset(train_path)
    scorer = FuzzyScorer(subj_count, verb_count, obj_count, sv_count, vo_count)

    gold_rows = []
    fuzzy_predictions = []
    baseline_predictions = []

    for _, row in test_df.iterrows():
        s = str(row["subject"]).lower().strip()
        v = str(row["verb"]).lower().strip()
        o = str(row["object"]).lower().strip()

        distractors = sample_distractors(train_df, s, v, o, n_distractors=n_distractors)

        words = [s, v, o] + distractors
        random.shuffle(words)

        gold_rows.append((s, v, o, words))

        fuzzy_predictions.append(find_best_structure(words, scorer, top_k=3))
        baseline_predictions.append(heuristic_baseline(words, scorer))

    fuzzy_metrics = compute_metrics(fuzzy_predictions, gold_rows)
    baseline_metrics = compute_metrics(baseline_predictions, gold_rows)

    print("Comparison Results with Distractors")
    print("----------------------------------")
    print(f"{'Method':<20}{'Subj Acc':<12}{'Verb Acc':<12}{'Obj Acc':<12}{'Exact Acc':<12}")
    print(
        f"{'Heuristic Baseline':<20}"
        f"{baseline_metrics['subject_acc']:<12.4f}"
        f"{baseline_metrics['verb_acc']:<12.4f}"
        f"{baseline_metrics['object_acc']:<12.4f}"
        f"{baseline_metrics['exact_acc']:<12.4f}"
    )
    print(
        f"{'Fuzzy Graph Model':<20}"
        f"{fuzzy_metrics['subject_acc']:<12.4f}"
        f"{fuzzy_metrics['verb_acc']:<12.4f}"
        f"{fuzzy_metrics['object_acc']:<12.4f}"
        f"{fuzzy_metrics['exact_acc']:<12.4f}"
    )
    print()
    print(f"Train unique triples: {len(train_triples)}")
    print(f"Test unique triples : {len(test_triples)}")
    print(f"Distractors per test: {n_distractors}")
    print()

    print("Sample fuzzy-model failed cases (up to 10):")
    for case in fuzzy_metrics["failed_cases"][:10]:
        print(f"Input : {case['input_words']}")
        print(f"Gold  : {case['gold']}")
        print(f"Pred  : {case['pred']}")
        print(f"Score : {case['score']:.4f}")
        print()


if __name__ == "__main__":
    for d in [0, 2, 4, 6]:
        print("\n====================================")
        print(f"Noise Robustness Experiment: {d} distractors")
        print("====================================")
        evaluate_system(n_distractors=d)
