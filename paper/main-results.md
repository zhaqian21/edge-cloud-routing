# Main results

Qwen3.5-9B BF16 and MiniCPM4.1-8B BF16 are each paired with Qwen3.8-Flash and LongCat-2.5 on the same 20,000 questions. Each dataset contains two panels of 2,000 questions. Fixed-budget routing methods select exactly 1,000 questions per panel for cloud inference. The tables report answer exact match (EM). MuSiQue follows the archived four-passage local and eight-passage cloud settings.

## Qwen3.5-9B + Qwen3.8-Flash

| Method | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average | Cloud Calls | API Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Reference endpoints* | | | | | | | | |
| All Local | 56.450% | 49.750% | 58.550% | 59.375% | 15.175% | 47.860% | 0 | $0.00 |
| All Cloud | 67.550% | 61.500% | 69.225% | 73.575% | 44.100% | 63.190% | 20,000 | $4.26 |
| *Fixed-budget routing* | | | | | | | | |
| Random Routing | 62.000% | 55.625% | 63.888% | 66.475% | 29.638% | 55.525% | 10,000 | $2.13 |
| Low-Coverage Routing | 62.875% | 55.300% | 64.925% | 66.775% | 29.775% | 55.930% | 10,000 | $2.11 |
| AutoMix1 | 65.025% | 59.275% | 67.550% | 72.125% | 31.500% | 59.095% | 10,000 | $2.14 |
| Outcome Router | 65.500% | 57.625% | 68.050% | 68.050% | 31.375% | 58.120% | 10,000 | $2.18 |
| RouteLLM-BERT | 61.700% | 57.250% | 64.525% | 67.275% | 30.025% | 56.155% | 10,000 | $2.13 |
| OpenJev | 61.400% | 56.525% | 63.700% | 65.950% | 29.000% | 55.315% | 10,000 | $2.13 |
| Hybrid LLM | 62.550% | 55.275% | 63.625% | 65.275% | 29.200% | 55.185% | 10,000 | $2.15 |
| Ours | **66.375%** | **60.400%** | **69.425%** | **73.450%** | **32.225%** | **60.375%** | 10,000 | $2.17 |

## Qwen3.5-9B + LongCat-2.5

| Method | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average | Cloud Calls | API Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Reference endpoints* | | | | | | | | |
| All Local | 56.450% | 49.750% | 58.550% | 59.375% | 15.175% | 47.860% | 0 | $0.00 |
| All Cloud | 63.600% | 57.650% | 68.250% | 65.750% | 36.675% | 58.385% | 20,000 | $7.13† |
| *Fixed-budget routing* | | | | | | | | |
| Random Routing | 60.025% | 53.700% | 63.400% | 62.563% | 25.925% | 53.123% | 10,000 | $3.57† |
| Low-Coverage Routing | 60.850% | 53.075% | 64.775% | 62.325% | 25.675% | 53.340% | 10,000 | $3.53† |
| AutoMix1 | 62.250% | 56.750% | 66.500% | 68.275% | 27.950% | 56.345% | 10,000 | $3.58 |
| Outcome Router | 62.725% | 54.800% | 67.450% | 63.150% | 26.825% | 54.990% | 10,000 | $3.62† |
| RouteLLM-BERT | 59.800% | 54.525% | 63.975% | 62.875% | 26.450% | 53.525% | 10,000 | $3.56† |
| OpenJev | 60.125% | 53.825% | 64.700% | 62.225% | 25.925% | 53.360% | 10,000 | $3.61† |
| Hybrid LLM | 59.625% | 53.450% | 63.800% | 61.400% | 25.000% | 52.655% | 10,000 | $3.61† |
| Ours | **63.275%** | **57.450%** | **68.600%** | **69.150%** | **28.350%** | **57.365%** | 10,000 | $3.60† |

## MiniCPM4.1-8B + Qwen3.8-Flash

| Method | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average | Cloud Calls | API Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Reference endpoints* | | | | | | | | |
| All Local | 45.175% | 23.025% | 56.000% | 30.725% | 9.575% | 32.900% | 0 | $0.00 |
| All Cloud | 67.550% | 61.500% | 69.225% | 73.575% | 44.100% | 63.190% | 20,000 | $4.26 |
| *Fixed-budget routing* | | | | | | | | |
| Random Routing | 56.363% | 42.263% | 62.613% | 52.150% | 26.838% | 48.045% | 10,000 | $2.13 |
| Low-Coverage Routing | 56.275% | 39.950% | 62.925% | 51.575% | 26.725% | 47.490% | 10,000 | $2.11 |
| AutoMix1 | 60.075% | 47.200% | 65.800% | 55.650% | 27.425% | 51.230% | 10,000 | $2.14 |
| Outcome Router | 59.050% | 44.250% | 65.000% | 53.875% | 27.225% | 49.880% | 10,000 | $2.14 |
| RouteLLM-BERT | 56.375% | 47.200% | 63.475% | 51.950% | 27.200% | 49.240% | 10,000 | $2.13 |
| OpenJev | 56.800% | 46.175% | 63.575% | 52.075% | 27.725% | 49.270% | 10,000 | $2.12 |
| Hybrid LLM | 57.125% | 41.375% | 63.025% | 50.900% | 25.525% | 47.590% | 10,000 | $2.14 |
| Ours | **61.750%** | **47.550%** | **68.000%** | **57.075%** | **28.000%** | **52.475%** | 10,000 | $2.13 |

## MiniCPM4.1-8B + LongCat-2.5

| Method | HotpotQA | 2Wiki | TriviaQA | DROP | MuSiQue | Average | Cloud Calls | API Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Reference endpoints* | | | | | | | | |
| All Local | 45.175% | 23.025% | 56.000% | 30.725% | 9.575% | 32.900% | 0 | $0.00 |
| All Cloud | 63.600% | 57.650% | 68.250% | 65.750% | 36.675% | 58.385% | 20,000 | $7.13† |
| *Fixed-budget routing* | | | | | | | | |
| Random Routing | 54.388% | 40.338% | 62.125% | 48.238% | 23.125% | 45.643% | 10,000 | $3.57† |
| Low-Coverage Routing | 54.250% | 37.725% | 62.775% | 47.125% | 22.625% | 44.900% | 10,000 | $3.53† |
| AutoMix1 | 57.675% | 45.025% | 64.900% | 51.875% | 23.725% | 48.640% | 10,000 | $3.57† |
| Outcome Router | 56.900% | 43.075% | 63.575% | 49.900% | **24.625%** | 47.615% | 10,000 | $3.60† |
| RouteLLM-BERT | 54.475% | 44.475% | 62.925% | 47.550% | 23.625% | 46.610% | 10,000 | $3.56† |
| OpenJev | 55.350% | 41.875% | 63.075% | 48.075% | 24.175% | 46.510% | 10,000 | $3.60† |
| Hybrid LLM | 55.250% | 42.550% | 63.150% | 47.750% | 22.450% | 46.230% | 10,000 | $3.57† |
| Ours | **59.100%** | **45.450%** | **67.225%** | **53.625%** | 23.825% | **49.845%** | 10,000 | $3.56† |

Bold marks the highest EM in each column within the 10,000-call group. Ours uses one self-verification per question. Random Routing reports exact expected EM and API cost under uniform sampling without replacement within each panel. API Cost shows historical cloud charges, converted to USD at USD 1 = CNY 6.7131 using the central parity rate published on 20 November 2026. The † symbol marks known-charge subtotals where the LongCat ledger lacks charges for some requests. [Exchange rate source](https://fec.mofcom.gov.cn/article/zyfw/jrfw/jrfwywzn/jrfwwh/hlfxglzy/202611/9514.html)

The selection, scoring, and pricing rules are documented in the frozen baseline protocol. The same-budget ablation and single-verification comparisons are tracked in the ablation protocol. [Baseline protocol](protocol.md) · [Ablations](protocol.md#ablation-and-sensitivity)
