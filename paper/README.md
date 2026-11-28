# Reproduce the paper tables

Replay uses the recorded local and cloud answer outcomes for 20,000 questions. A CPU can check every published result without making an API call or loading model weights.

Download the [frozen numeric input (2.1 MB)](https://github.com/zhaqian21/edge-cloud-routing/releases/download/paper-v1/paper-replay-v1.json.gz). From the repository root, use Python 3.9.12 and run:

```sh
python -m pip install -r requirements-replay.txt
python -m paper.reproduce paper-replay-v1.json.gz
```

The verifier checks the input SHA-256, the five result documents, ten panel quotas, frozen score-based choices and the paired confidence intervals. It exits successfully with `"passed": true` and `"differences": []` when all 90 rows match.

| Result document | Rows checked |
| --- | ---: |
| [Four local/cloud pairings](main-results.md) | 40 |
| [Component ablations and gains](component-ablation.md) | 10 |
| [Paired comparisons with AutoMix1](paired-comparison-automix1.md) | 4 |
| [Cloud budget sensitivity](cloud-budget-sensitivity.md) | 22 |
| [Verification count sensitivity](verification-sensitivity.md) | 14 |

The input contains panel positions, binary exact-match outcomes, recorded charges, numerical routing scores, verification rankings, cutoff groups and frozen selections. See the [evaluation protocol and source revisions](protocol.md), the [model and checksum lock](reproduction-lock.json) and the [narrated demonstration](demo.md).
