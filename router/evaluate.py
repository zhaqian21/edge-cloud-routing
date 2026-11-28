"""Independently score both edge models and verify their selections against the paper."""
import argparse
import json
from pathlib import Path

import joblib
import numpy as np
from threadpoolctl import threadpool_limits

from .digests import FEATURES_SHA256, REPLAY_SHA256
from .policy import COUNTS, features, net_gain, read_gzip, select


def require_selection(selected, expected, description):
    if set(selected) != set(expected) or len(expected) != len(selected):
        raise ValueError(f"Frozen cloud selection differs: {description}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("features", type=Path)
    parser.add_argument("replay", type=Path)
    parser.add_argument("--models", required=True, type=Path)
    parser.add_argument("--checks", nargs="+", type=int, choices=COUNTS, default=COUNTS)
    args = parser.parse_args()
    bank = read_gzip(args.features, FEATURES_SHA256)
    replay = read_gzip(args.replay, REPLAY_SHA256)["panels"]
    if set(replay) != set(bank["panels"]) or len(replay) != 10:
        raise ValueError("Panel mismatch")
    correct = {}
    checks_done = 0
    max_delta = 0.0
    with threadpool_limits(limits=4):
        for panel, edges in bank["panels"].items():
            domain = panel.split("/")[1]
            ledger = replay[panel]
            for edge, samples in edges.items():
                for n in args.checks:
                    if edge == "minicpm" and n != 1:
                        continue
                    if len(samples) != 2000:
                        raise ValueError(f"Expected 2,000 questions in {panel}")
                    model, temp = joblib.load(args.models / f"{domain}-{n}.joblib")
                    x = np.asarray([features(row, n) for row in samples], dtype=float)
                    gains = net_gain(model, x, temp)
                    ref = bank["references"][domain][str(n)]
                    delta = float(np.max(np.abs(gains - ref["scores"][panel + "/" + edge])))
                    if delta > 1e-8 or temp != ref["temperature"]:
                        raise ValueError(f"Score mismatch for {edge}, {panel}, {n} checks")
                    max_delta = max(max_delta, delta)
                    confidence = x[:, 5] if n else None
                    selected = select(gains, 1000, confidence)
                    if edge == "qwen":
                        method = {0:"zero_direct", 1:"single_pure", 2:"gain2", 4:"gain4", 8:"gain8"}[n]
                        require_selection(selected, ledger["verification_choices"][method], method)
                        if n:
                            automix = select(np.zeros(len(gains)), 1000, confidence)
                            require_selection(automix, ledger["verification_choices"][f"automix{n}"], "AutoMix")
                    if n == 1:
                        automix = select(np.zeros(len(gains)), 1000, confidence)
                        for cloud in ("flash", "longcat"):
                            pair = edge + "-" + cloud
                            local_em = np.asarray(ledger["local"][edge])
                            cloud_em = np.asarray(ledger["cloud"][cloud])
                            for method, indices in (("ours", selected), ("automix1", automix)):
                                require_selection(indices, ledger["choices"][pair][method], pair + "/" + method)
                                num = int(local_em.sum() + (cloud_em[indices] - local_em[indices]).sum())
                                name = pair + "/" + method
                                correct[name] = correct.get(name, 0) + num
                    checks_done += len(x)
    print(json.dumps({"item_scores_checked": checks_done, "max_absolute_gain_difference": max_delta,
                      "correct_out_of_20000": correct}, indent=2))


if __name__ == "__main__":
    main()
