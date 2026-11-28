# Evaluation protocol

Five question-answering datasets contribute two panels of 2,000 questions each. The main comparison allocates 1,000 cloud calls to each panel. All methods in a local/cloud pairing see the same paired answer outcomes. The score is exact match (EM). On MuSiQue the local generator read four retrieved passages and the cloud generator read eight. Results there include the difference in available evidence.

## Routing and scoring

The proposed method asks the local answer model to verify its own answer against the evidence once. Lower verification confidence gets priority for cloud routing. Within a tie, the router ranks by estimated probability of a cloud rescue minus estimated probability of spoiling a correct local answer. It uses a stable item order when both scores tie. AutoMix1 provides the matched one-check control.

Random Routing draws uniformly within each panel under its exact quota. The tables report its analytical expected EM and cost. Low-Coverage Routing sends the questions with the lowest lexical overlap with their evidence first. RouteLLM-BERT, OpenJev, Outcome Router and Hybrid LLM use their archived scores or selections. The PyTorch-based Outcome Router comparison uses a Qwen3.5-4B backbone and held-out-domain evaluation. The Qwen3.5-9B + Flash training protocol used six epochs, seed 42 and an effective batch size of 32.

For each routed question the scorer uses the recorded cloud correctness and charge; the remaining questions retain their local correctness. API Cost reports historical cloud charges, converted at CNY 6.7131 per USD. LongCat cells marked † contain known-charge subtotals. The paired intervals compare the two methods on the same items using 10,000 draws with seed 20261122. Within each domain the same sampled group multiplicities apply to both panels. The interval is the central 95% of the resulting average EM differences.

## Ablation and sensitivity

The supplementary experiments hold the answer pair fixed at Qwen3.5-9B BF16 and Qwen3.8-Flash. Training the four-state gain predictor and calibrating its scores used only source domains for each held-out domain. The zero-check arm drops verification features and ranks directly by estimated net gain. The random tie control keeps the verification order and allocates the remaining cutoff-tie slots uniformly. The verification-count experiment uses 1, 2, 4 and 8 checks under the same 50% cloud quota. The single-check budget sweep varies the quota from 0% through 100% in ten-point increments.

## Source revisions

| Research record | Frozen revision | Contents carried into this release |
| --- | --- | --- |
| Paper Writing, PR 211 | `dfee24e79f79e7cf1749bbdd38c02cffe74c5317` | Five result documents, demo, narration, subtitles and ten-shot script |
| Frozen table reproduction, PR 213 | `5d5232416a106a649b717ab9ea38d751284ea395` | Numeric replay package, scoring and confidence interval implementation, model and file digests |
| Baseline protocol | `b67aaceb6a258bae0318a6df24f814263eba95ce` | Fixed-budget baseline selection, grading, target-pair training and pricing |
| Verification ablations, PR 210 | `03330d69ec0c06db4cb476a8a03211d65c90de10` | Archived zero-check, gain ranking, random-tie and budget-sweep protocol |

The published replay package has SHA-256 `160a18edcd6988777a8252f09042b4f829d20a5550957db4637b450f0d4f67d3`. Table cells match the frozen paper byte for byte. The lock records both the historical and public document hashes so the rewritten reference links can be audited separately from the reported values.
