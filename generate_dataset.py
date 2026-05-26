import random
import csv

random.seed(42)

subjects_by_type = {
    "human": [
        "boy", "girl", "student", "teacher", "chef", "man", "woman",
        "child", "farmer", "doctor", "player", "driver", "artist",
        "singer", "worker", "police", "nurse"
    ],
    "animal": [
        "dog", "cat", "horse", "monkey", "bird"
    ]
}

verb_object_map = {
    "eat": ["food", "apple", "banana", "rice", "bread", "cake", "fish"],
    "drink": ["milk", "water", "juice", "tea", "coffee"],
    "play": ["football", "cricket", "tennis", "game", "guitar", "piano"],
    "read": ["book", "novel", "magazine", "newspaper"],
    "write": ["letter", "essay", "story", "report"],
    "cook": ["rice", "fish", "meal", "food"],
    "drive": ["car", "bus", "truck"],
    "carry": ["bag", "basket", "box"],
    "kick": ["ball", "football"],
    "throw": ["ball", "stone"],
    "watch": ["tv", "movie", "match"]
}

valid_subjects_for_verb = {
    "eat": subjects_by_type["human"] + subjects_by_type["animal"],
    "drink": subjects_by_type["human"] + subjects_by_type["animal"],
    "play": subjects_by_type["human"] + ["dog", "cat"],
    "read": subjects_by_type["human"] + ["dog"],   # weak noise
    "write": subjects_by_type["human"],
    "cook": subjects_by_type["human"] + ["monkey"],  # weak noise
    "drive": ["man", "woman", "driver", "teacher", "doctor", "worker", "police"],
    "carry": subjects_by_type["human"] + subjects_by_type["animal"],
    "kick": subjects_by_type["human"] + ["dog"],
    "throw": subjects_by_type["human"] + ["monkey"],
    "watch": subjects_by_type["human"] + subjects_by_type["animal"]
}

# Rare but still allowed combinations to make the task harder
rare_pairs = [
    ("teacher", "eat", "apple"),
    ("doctor", "drink", "coffee"),
    ("dog", "read", "book"),
    ("cat", "watch", "tv"),
    ("monkey", "cook", "rice"),
    ("student", "play", "piano"),
    ("artist", "write", "story"),
    ("nurse", "drive", "car"),
    ("boy", "watch", "movie"),
    ("girl", "carry", "bag")
]


def generate_core_examples():
    rows = []

    # Dense coverage: many valid combinations
    for verb, objects in verb_object_map.items():
        subjects = valid_subjects_for_verb[verb]

        for subj in subjects:
            sampled_objects = random.sample(objects, min(len(objects), max(2, len(objects) // 2)))
            for obj in sampled_objects:
                rows.append([subj, verb, obj])

    return rows


def generate_extra_examples(n=250):
    rows = []

    verbs = list(verb_object_map.keys())

    for _ in range(n):
        verb = random.choice(verbs)
        subj = random.choice(valid_subjects_for_verb[verb])

        # Mostly valid common object, sometimes rarer choice
        if random.random() < 0.8:
            obj = random.choice(verb_object_map[verb])
        else:
            obj = random.choice(verb_object_map[verb])

        rows.append([subj, verb, obj])

    return rows


def add_rare_examples(rows, repeat_each=4):
    for triple in rare_pairs:
        for _ in range(repeat_each):
            rows.append(list(triple))
    return rows


def deduplicate_and_shuffle(rows):
    # Keep duplicates partially because frequency matters, but remove exact overconcentration
    # by limiting each triple count.
    capped = {}
    for row in rows:
        key = tuple(row)
        capped[key] = capped.get(key, 0) + 1

    final_rows = []
    for key, count in capped.items():
        keep = min(count, 6)   # cap repetition
        for _ in range(keep):
            final_rows.append(list(key))

    random.shuffle(final_rows)
    return final_rows


def save_csv(rows, path="data/svo_dataset.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["subject", "verb", "object"])
        writer.writerows(rows)


if __name__ == "__main__":
    rows = []
    rows.extend(generate_core_examples())
    rows.extend(generate_extra_examples(350))
    rows = add_rare_examples(rows, repeat_each=5)
    rows = deduplicate_and_shuffle(rows)

    save_csv(rows)
    print(f"Dataset generated with {len(rows)} rows.")
