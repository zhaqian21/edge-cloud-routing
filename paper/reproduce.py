"""Recompute all five paper result documents from frozen choices and outcome ledgers."""
import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from .cohort import BATCHES, DOMAINS, MODEL_PAIRS, QWEN_FLASH

PAIR_HEADINGS = (
    "Qwen3.5-9B + Qwen3.8-Flash",
    "Qwen3.5-9B + LongCat-2.5",
    "MiniCPM4.1-8B + Qwen3.8-Flash",
    "MiniCPM4.1-8B + LongCat-2.5",
)
METHODS = {
    "All Local": "all_local", "All Cloud": "all_cloud", "Random Routing": "random",
    "Low-Coverage Routing": "low_coverage", "AutoMix1": "automix1",
    "Outcome Router": "outcome_router", "RouteLLM-BERT": "routellm_bert",
    "OpenJev": "openjev", "Hybrid LLM": "hybrid", "Ours": "ours",
}
VERIFICATIONS = {
    "All Local": "all_local", "Zero Verification": "zero_direct",
    "Random Tie-Break": "random_tie", "Ours": "single_pure",
    **{f"AutoMix{n}": f"automix{n}" for n in (1, 2, 4, 8)},
    **{f"Net-Gain Tie-Break ({n})": "single_pure" if n == 1 else f"gain{n}" for n in (1, 2, 4, 8)},
}
EXPECTED_ROWS = {"main-results.md": 40, "component-ablation.md": 10, "paired-comparison-automix1.md": 4,
                 "cloud-budget-sensitivity.md": 22, "verification-sensitivity.md": 14}


def chosen_metrics(local, cloud, usage, ids):
    return (
        sum(local) + sum(cloud[i] - local[i] for i in ids),
        sum(usage[i] or 0 for i in ids),
        len(ids),
        sum(usage[i] is None for i in ids),
    )


def panel_metrics(panel, pair, method, *, mode="main", budget=1000):
    local_name, cloud_name = pair.split("-")
    local, cloud = panel["local"][local_name], panel["cloud"][cloud_name]
    usage = panel["usage"][cloud_name]
    size = len(local)
    if method == "all_local":
        return chosen_metrics(local, cloud, usage, ())
    if method == "all_cloud":
        return chosen_metrics(local, cloud, usage, range(size))
    if method == "random":
        return (Fraction(sum(local) + sum(cloud), 2), Fraction(sum(n or 0 for n in usage), 2),
                size // 2, Fraction(sum(n is None for n in usage), 2))
    if method == "random_tie":
        cut = panel["cutoff"]
        fixed = chosen_metrics(local, cloud, usage, cut["lower"])
        tie = cut["tied"]
        prob = Fraction(cut["slots"], len(tie))
        return (fixed[0] + prob * sum(cloud[i] - local[i] for i in tie),
                fixed[1] + prob * sum(usage[i] for i in tie), len(cut["lower"]) + cut["slots"], 0)
    if mode == "budget":
        ids = panel["budget_rankings"][method][:budget]
    elif mode == "verification":
        ids = panel["verification_choices"][method]
    else:
        ids = panel["choices"][pair][method]
    assert len(ids) == len(set(ids)) == (budget if mode == "budget" else 1000)
    return chosen_metrics(local, cloud, usage, ids)


def metrics(data, pair, method, **kwargs):
    rows = {
        domain: [panel_metrics(data["panels"][f"{batch}/{domain}"], pair, method, **kwargs)
                 for batch in BATCHES] for domain in DOMAINS
    }
    correct = [sum(row[0] for row in domain) for domain in rows.values()]
    quota = sum(row[1] for domain in rows.values() for row in domain)
    scale = data["flash_cny_per_quota"] if pair.endswith("-flash") else 1e-9
    usd = float(quota) * scale / data["cny_per_usd"]
    return (correct, sum(correct), sum(row[2] for domain in rows.values() for row in domain), usd,
            sum(row[3] for domain in rows.values() for row in domain))


def paired_interval(data, pair):
    local_name, cloud_name = pair.split("-")
    rng = np.random.default_rng(20261122)
    pieces = []
    for domain in DOMAINS:
        panels = [data["panels"][f"{batch}/{domain}"] for batch in BATCHES]
        counts = np.zeros((1 + max(max(panel["groups"]) for panel in panels), 2, 2), dtype=np.int32)
        for i, panel in enumerate(panels):
            groups = panel["groups"]
            rows = panel["choices"][pair]
            selected = set(rows["ours"])
            control = set(rows["automix1"])
            local, cloud = panel["local"][local_name], panel["cloud"][cloud_name]
            delta = [(c - l) * (int(idx in selected) - int(idx in control))
                     for idx, (l, c) in enumerate(zip(local, cloud))]
            np.add.at(counts[:, i, 0], groups, 1)
            np.add.at(counts[:, i, 1], groups, delta)
        draws = []
        for _ in range(100):
            size = len(counts)
            idx = rng.integers(0, size, size=(100, size))
            totals = counts[idx].sum(axis=1)
            assert (totals[:, :, 0] > 0).all()
            draws.append((totals[:, :, 1] / totals[:, :, 0]).mean(axis=1))
        pieces.append(np.concatenate(draws))
    return np.quantile(100 * np.mean(pieces, axis=0), [.025, .975]).tolist()


def fmt(values, signed=False):
    pattern = "{:+.3f}%" if signed else "{:.3f}%"
    return [pattern.format(float(v)) for v in values]


def differences(method, reference):
    a, at = method[:2]
    b, bt = reference[:2]
    return [(v - w) / 40 for v, w in zip(a, b)] + [(at - bt) / 200]


def table_cells(row):
    correct, total, calls, cost, unknown = row
    exact = [Fraction(c, 40) for c in correct] + [Fraction(total, 200)]
    em = [f"{(Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)}%"
          for x in exact]
    return [*em, f"{calls:,}", "$" + f"{cost:.2f}" + ("\u2020" if unknown else "")]


def rows(path):
    heading = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            heading = line[3:]
        if not line.startswith("|"):
            continue
        cells = [c.strip().replace("**", "").replace("\u2212", "-")
                 for c in line.strip("|").split("|")]
        if cells[0] in {"Method", "Cloud Ratio", "Verifications", "Edge Model", "Comparison"}:
            continue
        if not any(c and (c[0].isdigit() or c[0] in "+[") for c in cells):
            continue
        yield heading, cells


def verification(data, label):
    return metrics(data, QWEN_FLASH, VERIFICATIONS[label], mode="verification")


def expected_cells(path, heading, observed, data):
    label = observed[0]
    if path == "main-results.md":
        pair = MODEL_PAIRS[PAIR_HEADINGS.index(heading)]
        return [label, *table_cells(metrics(data, pair, METHODS[label]))]
    if path == "paired-comparison-automix1.md":
        pair = MODEL_PAIRS[PAIR_HEADINGS.index(f"{label} + {observed[1]}")]
        ref, ours = [metrics(data, pair, m) for m in ("automix1", "ours")]
        lower, upper = fmt(paired_interval(data, pair), True)
        return observed[:2] + [
            fmt([ref[1] / 200])[0], fmt([ours[1] / 200])[0],
            fmt([(ours[1] - ref[1]) / 200], True)[0], f"[{lower}, {upper}]", f"{ours[1] - ref[1]:+d}",
        ]
    if path == "cloud-budget-sensitivity.md":
        budget = int(label[:-1]) * 20
        auto, ours = [metrics(data, QWEN_FLASH, method, mode="budget", budget=budget)
                      for method in ("automix1", "single_pure")]
        ac, oc = table_cells(auto), table_cells(ours)
        if heading == "AutoMix1 and Net-Gain Tie-Break (1)":
            gain = differences(ours, auto)[-1]
            return [label, *(f"{a} / {o}" for a, o in zip(ac[:6], oc[:6])),
                    fmt([gain], gain != 0)[0], oc[-2], f"{ac[-1]} / {oc[-1]}"]
        return [label, *oc]
    if path == "component-ablation.md" and heading == "Component effects":
        left, right = label.split(" vs. ")
        return observed[:2] + fmt([differences(verification(data, left), verification(data, right))[-1]], True)
    if path == "verification-sensitivity.md" and heading == "Gain over AutoMix at the same verification count":
        left, right = observed[1].split(" vs. ")
        gains = differences(verification(data, left), verification(data, right))
        return observed[:2] + [fmt([gain], gain != 0)[0] for gain in gains]
    clean = label.rstrip("\u1d43\u1d47\u1d9c\u1d48\u1d49")
    return observed[:2] + table_cells(verification(data, clean))


def check(paper, data):
    counts = {}
    mismatches = []
    for name in EXPECTED_ROWS:
        for heading, observed in rows(paper / name):
            expected = expected_cells(name, heading, observed, data)
            if observed != expected:
                mismatches.append({"table": name, "section": heading, "row": observed[0],
                                   "paper": observed, "replayed": expected})
            counts[name] = counts.get(name, 0) + 1
    assert counts == EXPECTED_ROWS, counts
    return counts, mismatches


def verify_panels(data):
    assert data["schema"] == 1
    assert set(data["panels"]) == {f"{b}/{d}" for d in DOMAINS for b in BATCHES}
    positions = set(range(2_000))
    for name, panel in data["panels"].items():
        assert set(panel["local"]) == {"qwen", "minicpm"}, name
        assert set(panel["cloud"]) == set(panel["usage"]) == {"flash", "longcat"}, name
        assert all(len(sequence) == len(positions) and set(sequence) <= {0, 1}
                   for group in ("local", "cloud") for sequence in panel[group].values()), name
        assert all(len(sequence) == len(positions) and all(value is None or value >= 0 for value in sequence)
                   for sequence in panel["usage"].values()), name
        assert len(panel["groups"]) == len(positions) and min(panel["groups"]) >= 0, name
        assert set(panel["choices"]) == set(MODEL_PAIRS), name
        for pair, by_method in panel["scores"].items():
            for method, values in by_method.items():
                assert len(values) == len(positions), (name, pair, method)
                selected = sorted(positions, key=lambda i: (-values[i], i))[:1_000]
                assert set(selected) == set(panel["choices"][pair][method]), (name, pair, method)
        for rank in panel["budget_rankings"].values():
            assert set(rank) == positions and len(rank) == len(positions), name
        cut = panel["cutoff"]
        assert set(cut["lower"]).isdisjoint(cut["tied"]), name
        assert set(cut["lower"]) | set(cut["tied"]) <= positions, name
        assert len(cut["lower"]) + cut["slots"] == 1_000 and 0 < cut["slots"] <= len(cut["tied"]), name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--paper", type=Path, default=Path(__file__).resolve().parents[1] / "paper")
    parser.add_argument("--sha256")
    args = parser.parse_args()
    lock_path = Path(__file__).with_name("reproduction-lock.json")
    lock = json.loads(lock_path.read_bytes())
    for name, expected in lock["paper_file_sha256_lf"].items():
        observed = (args.paper / name).read_text(encoding="utf-8").encode()
        if hashlib.sha256(observed).hexdigest() != expected:
            raise SystemExit(f"Paper document failed SHA-256 verification: {name}")
    compressed = args.input.read_bytes()
    digest = hashlib.sha256(compressed).hexdigest()
    if (args.sha256 or lock["public_asset"]["sha256"]) != digest:
        raise SystemExit("Frozen paper input failed SHA-256 verification.")
    data = json.loads(gzip.decompress(compressed))
    verify_panels(data)
    counts, mismatches = check(args.paper, data)
    print(json.dumps({"passed": not mismatches, "asset_sha256": digest, "rows": counts,
                      "differences": mismatches}, indent=2))
    return int(bool(mismatches))


if __name__ == "__main__":
    raise SystemExit(main())
