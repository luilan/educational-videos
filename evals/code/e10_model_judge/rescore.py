"""Episode 10: rescore the judges against the reviewed answer key (review.json): the last-number rule mislabelled 5
right answers as wrong (each ends with a sentence that mentions another number), and one self-contradicting answer
counted as right. Reads answers.json and judgements.json (from judge.py).

    python rescore.py      # → rescored.json
"""
import json

from judge import metrics


def main():
    answers = json.load(open("answers.json"))
    J = json.load(open("judgements.json"))
    rv = json.load(open("review.json"))["relabelled"]
    reviewed = [dict(a, correct=rv[str(a["id"])]["correct"]) if str(a["id"]) in rv else a for a in answers]
    out = {"original_key": {"share_correct": sum(a["correct"] for a in answers) / len(answers)},
           "reviewed_key": {"share_correct": sum(a["correct"] for a in reviewed) / len(reviewed)}}
    for name, j in J.items():
        rating = {int(k): v for k, v in j["rating"].items()}
        verdict = {int(k): v for k, v in j["verdict"].items()}
        for key, ans in (("original_key", answers), ("reviewed_key", reviewed)):
            m = metrics(ans, rating, verdict)
            out[key][name] = {k: v for k, v in m.items() if not k.startswith("ratings_")}
            out[key][name]["ratings_right"], out[key][name]["ratings_wrong"] = m["ratings_right"], m["ratings_wrong"]
        h = verdict
        out.setdefault("disagree_with_original_key", {})[name] = sorted(a["id"] for a in answers if h.get(a["id"]) != a["correct"])
    json.dump(out, open("rescored.json", "w"), indent=1)
    for key in ("original_key", "reviewed_key"):
        for name in J:
            m = out[key][name]
            print(key, name, round(m["reference_agreement"], 3), round(m["reference_false_accept"], 3), round(m["rating_auc"], 3),
                  round(m["mean_rating_right"], 2), round(m["mean_rating_wrong"], 2), round(m["wrong_rated_8_plus"], 3))
    print(out["disagree_with_original_key"])


if __name__ == "__main__":
    main()
