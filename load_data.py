import pandas as pd
from collections import defaultdict

def load_dataset(path="data/svo_dataset.csv"):
    df = pd.read_csv(path)

    subj_count = defaultdict(int)
    verb_count = defaultdict(int)
    obj_count = defaultdict(int)

    sv_count = defaultdict(int)
    vo_count = defaultdict(int)

    for _, row in df.iterrows():
        s = row["subject"]
        v = row["verb"]
        o = row["object"]

        subj_count[s] += 1
        verb_count[v] += 1
        obj_count[o] += 1

        sv_count[(s, v)] += 1
        vo_count[(v, o)] += 1

    return subj_count, verb_count, obj_count, sv_count, vo_count
