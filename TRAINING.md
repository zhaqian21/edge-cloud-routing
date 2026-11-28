# Train and use the CPU router

The one-check router is the primary paper method. A local model answers a question, then checks that answer against its evidence. The router gives the lowest-confidence questions priority for cloud calls. When the budget cuts through a confidence tie, it chooses the questions with the highest estimated benefit from switching to the cloud.

## Reproduce the trained routers

Use Python 3.9.12 and the pinned CPU packages. Run the commands from the repository root in a virtual environment.

```bash
python -m pip install -r requirements-train.txt
gh release download paper-v1 --repo zhaqian21/edge-cloud-routing --pattern router-features-v1.json.gz --pattern paper-replay-v1.json.gz
python -m router.train router-features-v1.json.gz --output checkpoints
python -m router.evaluate router-features-v1.json.gz paper-replay-v1.json.gz --models checkpoints
```

Both archives are also available under [paper-v1](https://github.com/zhaqian21/edge-cloud-routing/releases/tag/paper-v1). The commands verify their SHA-256 digests. For the primary method alone, add `--checks 1` to both Python commands. The default refits five domain-held-out models for each of 0, 1, 2, 4 and 8 checks. Fitting uses four CPU threads.

**Training data.** The source bank contains the original Qwen3-4B and DeepSeek paired outcomes on HotpotQA, 2WikiMultiHopQA, TriviaQA, DROP and MuSiQue. Each domain contributes 500 training and 200 calibration examples. For each held-out domain, fit on the other four domains’ 2,000 training examples and calibrate on their 800 calibration examples. Transfer these frozen estimators to Qwen3.5-9B and MiniCPM4.1-8B. Each edge model uses its own answers and self-verifications. Its selected questions are shared by the Flash and LongCat cloud conditions.

**Four training outcomes.** Encode the target as `2 * local_correct + cloud_correct`. The labels in order are both wrong, cloud alone correct, local alone correct and both correct. Fit a histogram gradient-boosted classifier, choose the temperature that minimizes validation negative log likelihood, then compute `P(cloud alone correct) − P(local alone correct)`. Only the development data from the four source domains determines the temperature. Test correctness is used only to score the routed decisions.

**Features.** The first five columns are the log word counts of the local answer and evidence, a comparison cue in the question, the log question word count and a local-abstention indicator. Word counts use `log(1 + count)`. Verification adds the correct fraction among parsed decisions, valid fraction, scaled Bernoulli variance and between-batch standard deviation. The last feature is zero for one batch of checks. Zero-check routing uses the five surface features and ranks by predicted gain alone.

**Checks.** Training verifies every fold’s calibrated temperature and its four pre-calibration class probabilities on all source validation examples. Evaluation checks test gains against predictions from the archived ModelScope checkpoints to a tolerance of 1e-8. It checks the 1,000 selected positions in every 2,000-question panel, the AutoMix controls, and the resulting 20,000-question totals in each of the four main-table edge/cloud pairings. The MiniCPM main experiment used one check. Multi-check comparisons use Qwen3.5-9B.

## Route your own panel

Supply a JSON array of questions with the local answer, evidence documents and verbal verifier outputs. The answer model produces the verbal decisions. The CPU router consumes those decisions.

```json
[
  {
    "id": "example-01",
    "question": "What year did the observatory open?",
    "evidence": [{"title": "Observatory", "sentences": [{"index": 0, "text": "The observatory opened in 1988."}]}],
    "answer": "1988",
    "verifications": ["Verification Decision: The AI generated answer is Correct."]
  }
]
```

```bash
python -m router.predict panel.json --models checkpoints --domain hotpot --checks 1 --budget 1
```

Use the checkpoint for the held-out domain when reproducing a paper split. `--budget` selects an exact number of cloud calls within this panel. Output records contain the original ID, estimated gain and cloud decision. The AutoMix-style parser reads verdicts in the archived response format. The routing policy resolves equal confidence and equal gain by ascending question ID. Only load joblib checkpoints generated locally or verified against the published digest.

## Released numerical inputs

| Archive | Contents |
| --- | --- |
| `router-features-v1.json.gz` | Source-domain training and validation labels, numerical feature vectors and frozen reference probabilities; test vectors and reference gains indexed by anonymous panel position. |
| `paper-replay-v1.json.gz` | Historical local and cloud correctness, cloud charges, selections, grouping and ranking information used for table replay. |

The arrays keep the original ID ordering through anonymous integer positions so exact score ties select the same questions. All train and calibration splits retain their historical ordering. Text-based retrieval, answer generation and verifier inference are upstream steps; they are already represented in the released features. [Frozen results](paper/main-results.md)
