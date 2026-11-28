# Paired Comparison with AutoMix1

| Edge Model | Cloud Model | AutoMix1 EM | Ours EM | Absolute EM Gain | Paired 95% CI | Additional Correct Answers |
|---|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B | Qwen3.8-Flash | 59.095% | **60.375%** | +1.280% | [+1.024%, +1.538%] | +256 |
| Qwen3.5-9B | LongCat-2.5 | 56.345% | **57.365%** | +1.020% | [+0.771%, +1.270%] | +204 |
| MiniCPM4.1-8B | Qwen3.8-Flash | 51.230% | **52.475%** | +1.245% | [+0.905%, +1.573%] | +249 |
| MiniCPM4.1-8B | LongCat-2.5 | 48.640% | **49.845%** | +1.205% | [+0.889%, +1.520%] | +241 |

*Both methods use one self-verification per question and make 10,000 cloud calls on the same 20,000 questions. Confidence intervals use 10,000 paired bootstrap replicates grouped by question.*
