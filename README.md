# Edge–Cloud Routing

**Which questions should go to the cloud?** The local model answers and checks its answer once. Questions with the lowest verification confidence get the first cloud calls. At the budget cutoff, a lightweight predictor breaks ties by subtracting the probability of spoiling a correct answer from the probability of rescuing a wrong one.

[Project page and video](https://zhaqian21.github.io/edge-cloud-routing/) · [Paper tables](paper/main-results.md) · [ModelScope checkpoints](MODELS.md) · [Release downloads](https://github.com/zhaqian21/edge-cloud-routing/releases/tag/paper-v1)

## Results

Five datasets, two panels per dataset and 2,000 questions per panel. Each routing method sends 1,000 questions per panel to the cloud. Exact-match accuracy is averaged over HotpotQA, 2WikiMultiHopQA, TriviaQA, DROP and MuSiQue.

| Local model | Cloud API | AutoMix1 | Single check + net-gain tie-break |
| --- | --- | ---: | ---: |
| Qwen3.5-9B | Qwen3.8-Flash | 59.095% | **60.375%** |
| Qwen3.5-9B | LongCat-2.5 | 56.345% | **57.365%** |
| MiniCPM4.1-8B | Qwen3.8-Flash | 51.230% | **52.475%** |
| MiniCPM4.1-8B | LongCat-2.5 | 48.640% | **49.845%** |

The [full results](paper/main-results.md) include all-local and all-cloud references, other routing baselines, API costs and each domain separately. MuSiQue uses four passages locally and eight in the cloud. [Paired confidence intervals](paper/paired-comparison-automix1.md) · [Component ablation](paper/component-ablation.md) · [Verification sensitivity](paper/verification-sensitivity.md) · [Cloud budget sensitivity](paper/cloud-budget-sensitivity.md)

## Reproduce on CPU

From a checkout of this repository, use Python 3.9.12 in a clean environment. Download the assets from the release page or use the GitHub CLI. After downloading the inputs and installing dependencies, training and table replay run offline.

```sh
gh release download paper-v1 --pattern paper-replay-v1.json.gz --pattern router-features-v1.json.gz
python -m pip install -r requirements-replay.txt -r requirements-train.txt
python -m paper.reproduce paper-replay-v1.json.gz
python -m router.train router-features-v1.json.gz --output checkpoints
python -m router.evaluate router-features-v1.json.gz paper-replay-v1.json.gz --models checkpoints
```

The [replay guide](paper/README.md) covers all 90 reported rows and 10,000 paired bootstrap draws. The [training guide](TRAINING.md) describes the features, labels, held-out domains and selection checks. External baselines are evaluated from frozen decisions or scores. [Evaluation protocol and provenance](paper/protocol.md)

## Film and licensing

The [Sketchnote demo](paper/demo.md) includes the 1080p film, an isolated English voice track, bilingual subtitles and the ten-shot script. Project code is available under [Apache-2.0](LICENSE). See [third-party acknowledgments](THIRD_PARTY.md) and [license notices](licenses/) for benchmark sources, model terms and media credits.
