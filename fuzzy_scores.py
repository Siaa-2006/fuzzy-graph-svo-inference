import math

class FuzzyScorer:
    def __init__(self, subj_count, verb_count, obj_count, sv_count, vo_count, alpha=1.0):
        self.subj_count = subj_count
        self.verb_count = verb_count
        self.obj_count = obj_count
        self.sv_count = sv_count
        self.vo_count = vo_count
        self.alpha = alpha

        self.sum_subj = sum(subj_count.values())
        self.sum_verb = sum(verb_count.values())
        self.sum_obj = sum(obj_count.values())
        self.sum_sv = sum(sv_count.values())
        self.sum_vo = sum(vo_count.values())

        self.V = len(set(list(subj_count) + list(verb_count) + list(obj_count)))

    def prob(self, count, total, denom_size):
        return (count + self.alpha) / (total + self.alpha * denom_size)

    def score_structure(self, s, v, o):
        p_subj = self.prob(self.subj_count.get(s, 0), self.sum_subj, self.V)
        p_verb = self.prob(self.verb_count.get(v, 0), self.sum_verb, self.V)
        p_obj  = self.prob(self.obj_count.get(o, 0), self.sum_obj, self.V)

        p_sv = self.prob(self.sv_count.get((s, v), 0), self.sum_sv, self.V**2)
        p_vo = self.prob(self.vo_count.get((v, o), 0), self.sum_vo, self.V**2)

        # weights (tuned)
        w1, w2, w3, w4, w5 = 0.8, 1.2, 0.8, 1.5, 1.5

        score = (
            w1 * math.log(p_subj) +
            w2 * math.log(p_verb) +
            w3 * math.log(p_obj) +
            w4 * math.log(p_sv) +
            w5 * math.log(p_vo)
        )

        return {
            "score": score,
            "mu_subj": p_subj,
            "mu_verb": p_verb,
            "mu_obj": p_obj,
            "mu_sv": p_sv,
            "mu_vo": p_vo
        }
