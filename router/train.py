"""Refit the 25 released leave-one-domain-out CPU routers."""
import argparse
import json
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from threadpoolctl import threadpool_limits

from .policy import CLASSIFIER, COUNTS, DOMAINS, choose_temperature, features, read_gzip
from .digests import FEATURES_SHA256


def source_split(bank, held_out, split, checks):
    rows = [row for domain in DOMAINS if domain != held_out for row in bank[domain][split]]
    return np.asarray([features(row[1:], checks) for row in rows], dtype=float), np.asarray([row[0] for row in rows])


def refit(bank, references, output, counts):
    output.mkdir(parents=True, exist_ok=True)
    metrics = {}
    with threadpool_limits(limits=4):
        for domain in DOMAINS:
            for checks in counts:
                train_x, train_y = source_split(bank, domain, "train", checks)
                dev_x, dev_y = source_split(bank, domain, "dev", checks)
                if (len(train_y), len(dev_y)) != (2000, 800):
                    raise ValueError(f"Unexpected source split sizes for {domain}")
                model = HistGradientBoostingClassifier(**CLASSIFIER).fit(train_x, train_y)
                probabilities = model.predict_proba(dev_x)
                temperature = choose_temperature(probabilities, dev_y)
                frozen = references[domain][str(checks)]
                delta = float(np.max(np.abs(probabilities - frozen["dev_probabilities"])))
                if delta > 1e-8 or temperature != frozen["temperature"]:
                    raise ValueError(f"Refit mismatch for {domain} at {checks} checks: {delta}, {temperature}")
                key = f"{domain}-{checks}"
                joblib.dump((model, temperature), output / f"{key}.joblib", compress=3)
                metrics[key] = {"source_train": len(train_y), "source_dev": len(dev_y),
                                "temperature": temperature, "maximum_probability_difference": delta}
    return metrics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("features", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--checks", nargs="+", type=int, choices=COUNTS, default=COUNTS)
    args = parser.parse_args()
    bank = read_gzip(args.features, FEATURES_SHA256)
    result = refit(bank["source"], bank["references"], args.output, args.checks)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
