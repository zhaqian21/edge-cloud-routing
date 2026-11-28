# Which Questions Should Go to the Cloud?

Final ten-shot shooting script. Times mark visual transitions in the 24 fps cut. Each shot pairs the on-screen action with the English voice-over and its Chinese subtitles.

## 01 · Which questions should go to the cloud? (0:00.00–0:19.25)

A question and its evidence appear beside a laptop. The local answer gets a check mark. A cloud and a yellow call ticket appear to its right.

| English narration | 中文字幕 |
| --- | --- |
| When the answer is right there in the text, a small local model can find it. | 答案就写在原文里时，本地小模型就能找到。 |
| The evidence stays on your device, and you save an API call. | 资料留在设备上，也省下一次 API 调用。 |
| A cloud model can help connect scattered clues. | 线索分散时，云端模型能帮忙把它们连起来。 |
| But each call takes time and costs money. | 但每次调用都要等待、付费。 |
| Sometimes it even changes a right answer into a wrong one. | 有时还会把对答改错。 |
| So which question gets this cloud ticket? | 那么，这张上云券该给哪道题？ |

## 02 · One answer. One check. (0:19.25–0:35.71)

A magnifying glass checks the answer on the same laptop. Five cards line up from low to high confidence. The cutoff divides two tied cards. The yellow LAST CALL ticket sits to the right of the words “Two tied questions. One place left.”

| English narration | 中文字幕 |
| --- | --- |
| First, the local model answers. | 先让端侧模型答题。 |
| Then we ask that same model to check its answer against the evidence, just once. | 再让同一个模型对照证据检查自己的答案，只查一次。 |
| The least confident answers go to the front of the queue. | 核验时最没把握的答案，优先上云。 |
| Now there’s one cloud call left, and two questions have the same score. | 现在只剩一个上云名额，两道题却同分。 |
| Does sending either one help equally? | 把哪道送上去，效果都一样吗？ |

## 03 · When two questions tie (0:35.71–0:58.67)

Two panels show a missing evidence link and an already supported answer. The handwritten formula subtracts the chance of spoiling a correct answer from the chance of rescuing a wrong one. Apply it within the cutoff tie.

| English narration | 中文字幕 |
| --- | --- |
| On the first question, the local model missed a link. | 第一道题，本地漏了一条线索。 |
| The cloud might fix its answer. | 云端可能救回来。 |
| On the second, the local answer is already right. Switching might spoil it. | 第二道题，本地已经答对，换个答案反而可能改错。 |
| From past pairs of local and cloud answers, we learn to estimate both chances. | 我们从历史上成对的端云答案里估计这两种概率。 |
| Subtract the risk of spoiling an answer from the chance of fixing it. | 救回的概率减去改错的风险。 |
| That’s the expected net gain. | 这就是预计净收益。 |
| We use it only to break ties at the budget cutoff. | 只有在预算分界线上遇到同分题，我们才用净收益决定谁上云。 |

## 04 · Three ways to spend the budget (0:58.67–1:23.25)

A scoreboard compares all-local, all-cloud, random routing and the proposed method across five datasets. Highlight the 4.85-point accuracy gain over random routing at the same 50% cloud budget.

| English narration | 中文字幕 |
| --- | --- |
| Across five datasets, the local model alone gets about 48 percent right. | 在五个数据集上，全由端侧作答，正确率约为 48%。 |
| Sending everything to the cloud gets about 63 percent. | 全部上云，约为 63%。 |
| Send half the questions at random, and accuracy averages 55.5 percent. | 随机挑一半上云，平均正确率约为 55.5%。 |
| Choose that half with our method, and it reaches 60.4 percent. | 用我们的方法挑这一半，就达到 60.4%。 |
| That’s a gain of 4.85 percentage points, with exactly the same number of cloud calls. | 同样多的云调用，仅改变选题方式，正确率就提高了 4.85 个百分点。 |

## 05 · What does it take to train a router? (1:23.25–1:52.29)

At 10,000 cloud calls, compare six routing baselines with the proposed method. Alongside the scores, show 85.46 H20 GPU-hours for five Outcome Router training folds and 2.66 seconds for fitting and calibrating the lightweight predictor on existing features using four CPU threads.

| English narration | 中文字幕 |
| --- | --- |
| Of these six baselines, Outcome Router comes closest. | 六种基线中，最接近我们的是 Outcome Router。 |
| Training its four-billion-parameter router took 85 GPU-hours across five folds on H20 hardware. | 它的 4B 路由器五折训练累计用了约 85 个 H20 卡时。 |
| With the answer and verification features already in hand, | 有了答题和核验特征， |
| our lightweight predictor took under three seconds to fit and calibrate all five folds on four CPU threads. | 我们的轻量预测器只用四个 CPU 线程，不到三秒就完成了五折拟合与校准。 |
| With the same cloud-call budget and nearly identical API bills, we got 451 more answers right. | 上云名额相同，API 账单也几乎一样，我们多答对了 451 道。 |

## 06 · What does the cloud bill look like? (1:52.29–2:08.92)

Draw the all-cloud and routed API bills on the same scale. A yellow segment marks the $2.09 saved between $4.26 and $2.17. Underneath, show the change in accuracy from 63.190% to 60.375%.

| English narration | 中文字幕 |
| --- | --- |
| Here’s the trade-off against sending everything to the cloud. | 和全部上云相比，这里有一笔取舍。 |
| The API bill drops from four dollars twenty-six to two dollars seventeen. | API 账单从 4.26 美元降到 2.17 美元。 |
| The yellow gap is a 49 percent saving in cloud API fees. | 黄色这一段，就是省下的约 49% 云端 API 费用。 |
| Average accuracy falls by about 2.8 percentage points. | 对应的平均正确率降低了约 2.8 个百分点。 |

## 07 · Change the model. Change the provider. (2:08.92–2:22.79)

Cross the two local models, Qwen3.5-9B and MiniCPM4.1-8B, with Qwen3.8-Flash and LongCat-2.5. Each of the four cells shows its accuracy gain over Outcome Router.

| English narration | 中文字幕 |
| --- | --- |
| What if we switch the local model to MiniCPM, or the cloud model to LongCat? | 把端侧换成 MiniCPM，或者把云端换成 LongCat，结果如何？ |
| Across all four pairings, our method leads these six baselines on average. | 四种搭配下，我们的平均正确率都领先这六种基线。 |
| Each time, it gains over two percentage points on Outcome Router. | 每组都比 Outcome Router 高出两个百分点以上。 |

## 08 · What matters at the cutoff? (2:22.79–2:44.67)

Reveal three rows with the same cloud budget. Their accuracies are 58.430% for gain ranking alone, 58.993% for one check with random tie-breaking and 60.375% for one check with net-gain tie-breaking. Bracket the last two rows.

| English narration | 中文字幕 |
| --- | --- |
| Ranking by estimated gain alone, without verification, gives 58.43 percent accuracy. | 不做核验，直接按预计净收益排序，正确率是 58.43%。 |
| Now look at the bottom two rows. | 再看下面两行。 |
| Both check each answer once. Both prioritize low confidence. | 两种方法都只查一次，都优先把没把握的题送上云。 |
| The only change is what happens at a tie. | 唯一的区别是同分时怎么选。 |
| Choosing by net gain instead of drawing lots adds about 1.38 percentage points. | 把抽签换成按净收益选，平均正确率就提高了约 1.38 个百分点。 |

## 09 · How many checks are worth it? (2:44.67–3:04.75)

Draw one, two, four and eight verification marks. Going from 20,000 to 160,000 checks raises accuracy from 60.375% to 60.810%. Highlight the 0.435-point change and the 87 additional correct answers.

| English narration | 中文字幕 |
| --- | --- |
| More checks do help. | 多查几次确实有用。 |
| But on twenty thousand questions, going from one check to eight means running a hundred and forty thousand extra checks. | 但在两万道题上，从每题一次加到八次，就要额外做十四万次本地核验。 |
| Those extra checks produce 87 more correct answers. | 这些额外的核验最终多换来 87 道正确答案。 |
| Eight times as many checks, for a gain of less than half a percentage point. | 核验次数变成八倍，正确率只提高了不到半个百分点。 |
| That’s why we choose one check when local compute is limited. | 这就是端侧算力有限时，我们选择只查一次的理由。 |

## 10 · What if the budget changes? (3:04.75–3:30.58)

Trace accuracy across eleven cloud budgets. Circle 90% cloud use at 63.035%, next to the 63.190% all-cloud reference. Return to the yellow ticket, then close on the original ten-shot overview with the corrected ticket placement in thumbnail 2.

| English narration | 中文字幕 |
| --- | --- |
| What if the cloud budget changes? | 如果上云预算变了呢？ |
| With one local check per question, average accuracy rises at every step as we send more questions to the cloud. | 固定每题只查一次，逐档提高上云比例，五域平均正确率也逐档提高。 |
| At 90 percent, we’re just 0.155 percentage points below the all-cloud result, | 送九成题上云，正确率离全部上云只差 0.155 个百分点， |
| while saving one in ten cloud calls. | 还能省下一成云调用。 |
| So who gets the last ticket? | 所以，最后这张券该给谁？ |
| The question the cloud is most likely to turn from wrong to right. | 给那道最有希望因为上云而答对的题。 |
