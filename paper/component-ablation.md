# Component ablation

The comparison uses the same 20,000 paired Qwen3.5-9B BF16 and Qwen3.8-Flash answers as the main experiment. Each routing method allocates 1,000 cloud calls per dataset and panel, for 10,000 calls in total. The table reports answer exact match (EM).

| Method | Verification | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average | Cloud Calls | API Cost |
|---|:---:|---:|---:|---:|---:|---:|---:|---:|---:|
| All Localᵃ | No | 56.450% | 49.750% | 58.550% | 59.375% | 15.175% | 47.860% | 0 | $0.00 |
| Zero Verificationᵇ | No | 64.125% | 57.725% | 69.025% | 67.850% | **33.425%** | 58.430% | 10,000 | $2.12 |
| Random Tie-Breakᶜ | Yes | 64.884% | 59.245% | 67.320% | 72.050% | 31.466% | 58.993% | 10,000 | $2.15 |
| AutoMix1ᵈ | Yes | 65.025% | 59.275% | 67.550% | 72.125% | 31.500% | 59.095% | 10,000 | $2.14 |
| Oursᵉ | Yes | **66.375%** | **60.400%** | **69.425%** | **73.450%** | 32.225% | **60.375%** | 10,000 | $2.17 |

Yes denotes one self-verification per question. ᵃ Keeps the local answer. ᵇ Ranks questions by estimated net gain. ᶜ–ᵉ Prioritize questions with low verification confidence, then break ties at the cloud-call cutoff by uniform random sampling, ascending question ID, and descending estimated net gain, respectively.

Bold indicates the highest EM in each column within the 10,000-call group. Random Tie-Break reports expected performance and charges. API Cost is in USD and uses the exchange rate applied in the main results. [Main results](main-results.md) · [Experiment records](protocol.md#ablation-and-sensitivity)

## Component effects

| Comparison | Component Evaluated | Gain (ΔEM) |
|---|---|---:|
| Zero Verification vs. All Local | Net-gain routing | +10.570% |
| Random Tie-Break vs. Zero Verification | Single verification + confidence ranking | +0.563% |
| AutoMix1 vs. Random Tie-Break | Question-ID tie-breaking | +0.102% |
| Ours vs. Random Tie-Break | Net-gain vs. random tie-breaking | +1.382% |
| **Ours vs. AutoMix1** | **Net-gain vs. question-ID tie-breaking** | **+1.280%** |
