# Model checkpoints

The paper compares two locally deployed answer models, Qwen3.5-9B and MiniCPM4.1-8B, paired with the Qwen3.8-Flash and LongCat-2.5 cloud APIs. The routing weights below are separate from those answer models. The [offline table replay](paper/reproduce.py) uses the archived scores and selections, so it can run without downloading the weights.

## Routing models on ModelScope

| Model | Checkpoints | Frozen revision and file hashes |
| --- | ---: | --- |
| [Single-verification net-gain scorer (ours)](https://modelscope.cn/models/zhaqian/edge-cloud-risk-small-routers) | 25 | [18146ad · SHA-256 manifest](https://modelscope.cn/models/zhaqian/edge-cloud-risk-small-routers/resolve/18146adce08f9624ce6f6c423bdd7662cdcf163a/SHA256SUMS.txt) |
| [Outcome Router baseline](https://modelscope.cn/models/zhaqian/edge-cloud-risk-outcome) | 20 | [ff0e15d · SHA-256 manifest](https://modelscope.cn/models/zhaqian/edge-cloud-risk-outcome/resolve/ff0e15daff4a0b9d0af21a6c8b768a9a696057f4/SHA256SUMS.txt) |
| [Hybrid LLM baseline](https://modelscope.cn/models/zhaqian/routebert-hybrid-minicpm41-20261123) | 20 | [2dc1385 · SHA-256 manifest](https://modelscope.cn/models/zhaqian/routebert-hybrid-minicpm41-20261123/resolve/2dc1385de98eddd852b1a133beac41eb24d23fd6/SHA256SUMS.txt) |

For **ours**, use `paper/verifiers/1/` for the main results. It contains one scorer per held-out domain and the corresponding calibration parameters. The 0-, 2-, 4- and 8-check variants support the ablation and sensitivity tables. Outcome Router supplies a LoRA adapter and a scalar quality head for each edge/cloud pair and held-out domain. Hybrid LLM supplies a full classifier for each of the same 20 combinations.

The [reproduction lock](paper/reproduction-lock.json) records the full weight revisions, file sizes and SHA-256 digests. Hybrid LLM includes the [Microsoft MIT license](https://modelscope.cn/models/zhaqian/routebert-hybrid-minicpm41-20261123/resolve/2dc1385de98eddd852b1a133beac41eb24d23fd6/LICENSE). The frozen Small Routers and Outcome Router snapshots do not specify a separate checkpoint license.

## Upstream weights

| Paper role | Upstream source | License at the pinned revision |
| --- | --- | --- |
| Local answerer and self-verifier | [Qwen3.5-9B on ModelScope](https://modelscope.cn/models/Qwen/Qwen3.5-9B) | [Apache-2.0](https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Local answerer and self-verifier | [MiniCPM4.1-8B on ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM4.1-8B) | [Apache-2.0](https://huggingface.co/openbmb/MiniCPM4.1-8B/tree/3a8dfed9c79a45e07dbff95bcd49d792343fa1a3) |
| Outcome Router base | [Qwen3.5-4B on ModelScope](https://modelscope.cn/models/Qwen/Qwen3.5-4B) | [Apache-2.0](https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Hybrid LLM base | [DeBERTa-v3-large](https://huggingface.co/microsoft/deberta-v3-large/tree/64a8c8eab3e352a784c658aef62be1662607476f) | MIT |
| RouteLLM-BERT baseline | [bert_gpt4_augmented](https://huggingface.co/routellm/bert_gpt4_augmented/tree/86237e3df400762178ea98379477b8296e66d5e4) | [Apache-2.0](https://huggingface.co/routellm/bert_gpt4_augmented/blob/86237e3df400762178ea98379477b8296e66d5e4/LICENSE) |
| OpenJev baseline | [openjev-FP8](https://huggingface.co/openjev/openjev-FP8/tree/b273c468cdc86e75207b94e809052e36ffa17d31) | CC BY-NC 4.0 |
