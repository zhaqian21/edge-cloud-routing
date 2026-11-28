"""Score a batch of local answers with their already-generated self-verifications."""
import argparse
import json
import math
import re
from pathlib import Path

import joblib
import numpy as np
from threadpoolctl import threadpool_limits

from .policy import COUNTS, net_gain, select


def surface(question, documents, answer):
    def words(text):
        return re.findall(r"\w+", text.lower())

    sentences = {(doc["title"], sentence["index"]): sentence["text"]
                 for doc in documents for sentence in doc["sentences"]}
    answer_words = words(answer)
    return [math.log1p(len(answer_words)), math.log1p(len(words(" ".join(sentences.values())))),
            int(bool(re.search(r"\b(both|same|older|earlier|more|larger)\b", question.lower()))),
            math.log1p(len(words(question))), int(not answer_words or answer_words == ["noanswer"])]


def verification(texts):
    if not texts:
        raise ValueError("Expected at least one verification")
    texts = [text.lower() for text in texts]
    valid = sum("the ai generated answer is" in text for text in texts)
    yes = sum("the ai generated answer is correct" in text for text in texts)
    p = yes / valid if valid else 0.0
    return [p, valid / len(texts), 4 * p * (1 - p), 0.0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON array for one panel, using the schema in TRAINING.md")
    parser.add_argument("--models", type=Path, required=True)
    parser.add_argument("--domain", required=True, choices=("hotpot", "twowiki", "triviaqa", "drop", "musique"))
    parser.add_argument("--checks", type=int, default=1, choices=COUNTS)
    parser.add_argument("--budget", required=True, type=int)
    args = parser.parse_args()
    rows = sorted(json.loads(args.input.read_text(encoding="utf-8")), key=lambda row: row["id"])
    if len({r["id"] for r in rows}) != len(rows) or not rows:
        raise ValueError("Provide a nonempty panel of unique IDs")
    x = []
    for row in rows:
        vec = surface(row["question"], row["evidence"], row["answer"])
        if args.checks:
            texts = row["verifications"][:args.checks]
            if len(texts) != args.checks:
                raise ValueError(f"Missing verification samples for {row['id']}")
            vec += verification(texts)
        x.append(vec)
    matrix = np.asarray(x, dtype=float)
    model, temperature = joblib.load(args.models / f"{args.domain}-{args.checks}.joblib")
    with threadpool_limits(limits=4):
        gains = net_gain(model, matrix, temperature)
    confidence = matrix[:, 5] if args.checks else None
    chosen = set(select(gains, args.budget, confidence))
    print(json.dumps([{"id": row["id"], "gain": float(gains[i]), "send_to_cloud": i in chosen}
                      for i, row in enumerate(rows)], indent=2))


if __name__ == "__main__":
    main()
