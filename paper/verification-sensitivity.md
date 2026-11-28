# Sensitivity to verification count

The comparison reuses the 20,000 paired answers from Qwen3.5-9B BF16 and Qwen3.8-Flash. Each routing method uses 1,000 cloud calls per dataset and panel, for 10,000 calls in total. For each verification count, AutoMix and Net-Gain Tie-Break share the first 1, 2, 4, or 8 self-verifications from the same archived responses.

| Method | Verifications | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average | Cloud Calls | API Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| All Local | 0 | 56.450% | 49.750% | 58.550% | 59.375% | 15.175% | 47.860% | 0 | $0.00 |
| Zero Verification | 0 | 64.125% | 57.725% | 69.025% | 67.850% | **33.425%** | 58.430% | 10,000 | $2.12 |
| AutoMix1 | 1 | 65.025% | 59.275% | 67.550% | 72.125% | 31.500% | 59.095% | 10,000 | $2.14 |
| Net-Gain Tie-Break (1) | 1 | 66.375% | 60.400% | 69.425% | 73.450% | 32.225% | 60.375% | 10,000 | $2.17 |
| AutoMix2 | 2 | 65.425% | 59.775% | 67.575% | 73.000% | 32.475% | 59.650% | 10,000 | $2.15 |
| Net-Gain Tie-Break (2) | 2 | **66.575%** | 60.325% | 69.450% | 73.900% | 32.600% | 60.570% | 10,000 | $2.17 |
| AutoMix4 | 4 | 66.050% | 60.200% | 68.450% | 73.950% | 33.100% | 60.350% | 10,000 | $2.17 |
| Net-Gain Tie-Break (4) | 4 | 66.425% | 60.250% | **69.500%** | 74.125% | 33.100% | 60.680% | 10,000 | $2.17 |
| AutoMix8 | 8 | 66.175% | **60.650%** | 69.225% | 74.450% | 33.150% | 60.730% | 10,000 | $2.17 |
| Net-Gain Tie-Break (8) | 8 | 66.300% | **60.650%** | 69.450% | **74.525%** | 33.125% | **60.810%** | 10,000 | $2.17 |

Zero Verification ranks questions directly by estimated net gain after local answering. Bold denotes the highest EM in each column within the 10,000-call group. API Cost reports cloud charges in USD using the same conversion as the main table. [Main results](main-results.md) · [Experiment records](protocol.md#ablation-and-sensitivity)

## Gain over AutoMix at the same verification count

| Verifications | Comparison | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average Gain |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Net-Gain Tie-Break (1) vs. AutoMix1 | +1.350% | +1.125% | +1.875% | +1.325% | +0.725% | **+1.280%** |
| 2 | Net-Gain Tie-Break (2) vs. AutoMix2 | +1.150% | +0.550% | +1.875% | +0.900% | +0.125% | +0.920% |
| 4 | Net-Gain Tie-Break (4) vs. AutoMix4 | +0.375% | +0.050% | +1.050% | +0.175% | 0.000% | +0.330% |
| 8 | Net-Gain Tie-Break (8) vs. AutoMix8 | +0.125% | 0.000% | +0.225% | +0.075% | −0.025% | +0.080% |

Gain is the absolute EM difference between Net-Gain Tie-Break and AutoMix with the same verification count and cloud-call budget.
