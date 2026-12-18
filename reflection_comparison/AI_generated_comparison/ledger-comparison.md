# How repeatable was the extraction of the two ledgers?

**The pipeline was more consistent at identifying topics than at preserving the details needed to reproduce the study.** Of the 43 claims in your final ledger, 28 have a related entry in Mia’s ledger. Only 14 make the same main claim, and 10 also carry the same evidence label. The two runs agree on the broad experimental result but disagree on what to measure and how to calculate it.

The most consequential example is the number of updates between weight reductions. Both runs label the rule `PROVEN`. They give different formulas, and neither matches [the paper’s rule on pages 24–25](https://arxiv.org/pdf/1604.06498v3#page=24). Agreement on a label alone would miss this error.

## How much do the ledgers overlap?

I compared **your final `ledger.yaml`** with **`ledger_mia.yaml`**, called Mia’s ledger below. Both name Ma and Zheng’s [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3), commit [`c80b634`](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d), the same extraction label and date, and the same file format. Neither has entries under `notation` or `author_questions`. I excluded the earlier `ledger-v1.yaml`.

| What counts as overlap | Pairs | Share of your claims | Share of Mia’s claims |
|---|---:|---:|---:|
| Related topic, including differing statements | 28 | 28/43 (65.1%) | 28/37 (75.7%) |
| Same main claim | 14 | 14/43 (32.6%) | 14/37 (37.8%) |
| Same main claim and same evidence label | 10 | 10/43 (23.3%) | 10/37 (27.0%) |
| Identical claim text | 1 | 1/43 (2.3%) | 1/37 (2.7%) |

Each row is a subset of the one above it. The percentages differ because the ledgers contain different numbers of claims. **None of the claim or assumption IDs match exactly.** Only one claim and one assumption have identical `text` fields. Matching names or sentences alone would miss nearly all the overlap.

**How I matched them.** I read each claim with its qualifiers and source references, then paired it with at most one entry in the other ledger. A close match makes the same central statement about the same method or result. I allowed extra detail and used the cited source to resolve wording differences. I counted a shared subject separately when the comparison, outcome, scope or formula changed. Labels did not determine pairings. The appendix gives every pairing and the unpaired line numbers.

Two pairs illustrate the judgment involved. For instance, “lower variance” is more specific than “higher stability,” and a lower bound on improvement is more specific than a general improvement claim. Reclassifying just those two pairs as related reduces the close count to **12 of 43 and 12 of 37**. The broader count stays at 28. A single entry can also split into several in the other file. An unpaired entry therefore need not represent a missing idea.

<!-- ## What repeats reliably in these two files?

Both describe a method that reduces small weights toward zero, tracks which features remain useful and changes how aggressively it removes them. Both identify the five classification datasets and report that the selected features are more consistent when the training order changes. The latter claim holds up well. In the paper’s [Table 4](https://arxiv.org/pdf/1604.06498v3#page=34), the proposed method scores higher in nine of ten comparisons and ties in one.

The overall mix of labels also looks similar. These are the ledgers’ own judgments about evidence.

| Claim label | Yours, 43 claims | Mia’s, 37 claims |
|---|---:|---:|
| `PROVEN` | 13 (30.2%) | 12 (32.4%) |
| `SHOWN` | 10 (23.3%) | 10 (27.0%) |
| `ASSERTED` | 20 (46.5%) | 15 (40.5%) |

**Similar totals hide disagreements about individual claims.** Among the 14 close pairs, 10 agree on the label (71.4%). In all four differences, your ledger says `ASSERTED`. Mia’s says `PROVEN` for the reduction in bias, the first group of updates in Lemma 2, and the bound in Theorem 1. It says `SHOWN` for the lack of a preference for features of particular densities. The [paper presents Lemma 2 and Theorem 1 explicitly](https://arxiv.org/pdf/1604.06498v3#page=21), with conditions that matter for interpreting them.

The supporting references also differ. Six close pairs have nonempty `evidence` lists in both files, five have them only in Mia’s and three have none in either file. Five of the six cite the same numbered figure, table or lemma. An empty `evidence` list can still have a quotation in the separate `source` field.

The two files also connect claims to different supporting conditions. Among the 14 close pairs, seven have a `depends_on` link in only one ledger. For example, your Theorem 1 entry (line 482) points to four assumptions. Mia’s corresponding entry (line 413) points to two lemmas and a general assumption about regularity. A reader following the links would check different prerequisites. -->

## Differences that change a reproduction

The following checks separate agreement between runs from agreement with the paper. They focus on the five calculations tested earlier and on two decisions that affect how results are judged. Line numbers refer to the `id` line in the named input file.

| Decision | Your final ledger | Mia’s ledger | What the paper supports |
|---|---|---|---|
| How to reduce a weight | Names the operation every K updates, line 228. | Mentions the baseline operation in a qualification, line 194. | Neither gives the full rule in these entries. [Equation (5)](https://arxiv.org/pdf/1604.06498v3#page=7) reduces the magnitude by the threshold and stops at zero. |
| How to change the rejection rate | `PROVEN`, line 376. Says the rate decreases with the sparsity measure. | `ASSERTED`, line 315. Says the rate falls as that measure falls. | [Equation (12)](https://arxiv.org/pdf/1604.06498v3#page=17) defines the input as the fraction of features retained. Neither ledger supplies both branches. The printed equation and nearby prose also point in different directions, so the convention matters. |
| How to choose the threshold | Says “smallest” even though the source quote uses an upper limit, line 362. | Preserves the upper limit, line 304. | [Equation (11)](https://arxiv.org/pdf/1604.06498v3#page=16) uses the least upper bound. The fraction printed below it falls to zero above the largest observed ratio. With finite nonempty data, arbitrarily large thresholds qualify. The intended finite rule needs clarification. |
| When to reuse earlier observations | A separate claim cites Equation (16), line 511. The source includes the fallback value of 1. | Discusses why earlier counts may help, line 458. No separate Equation (16) rule. | [Section 5](https://arxiv.org/pdf/1604.06498v3#page=24) uses a cutoff twice. Carry earlier counts only when their total is below the cutoff. Divide only when the new total is above it. Otherwise return 1. |
| How many updates to group together | Uses `K₀ log(1 + α d)` and treats d as a count, line 527. | Writes `K₀ log(1/α)^d`, line 477. | In [§5](https://arxiv.org/pdf/1604.06498v3#page=24), d is the previous fraction retained. Round `K₀ log(1 / (α d))` up to a whole number. The [reported experiments](https://arxiv.org/pdf/1604.06498v3#page=29) instead fix the group size at 5. |
| How to measure agreement across training orders | Kendall tau distance between weight vectors, line 85, repeated in the diagnostic list. | Cohen’s κ on sets of selected features, lines 495 and 525. | Mia’s description matches [Equation (17)](https://arxiv.org/pdf/1604.06498v3#page=26). The paper compares which features were selected, using [50 random training orders](https://arxiv.org/pdf/1604.06498v3#page=28). |
| How the expected regret grows with the number of updates T | Describes a tighter bound, without a separate entry for Corollary 1. | Gives `O(T)` at line 430 and calls it an improvement over `O(√T)` in the transfer card. | [Corollary 1](https://arxiv.org/pdf/1604.06498v3#page=23) gives the stronger square-root bound on expected regret, the accumulated excess loss including the penalty. A linear bound is weaker. |

These differences cut both ways. Your ledger preserves more of the rule for reusing earlier counts. Mia’s preserves the published stability measure. Neither file can safely replace the paper for all seven decisions.

## Assumptions, review and reuse

### Which assumptions recur?

Both lists contain 12 entries. Three pairs make the same main assumption (25% of each list). A fourth quotes the same passage but adds a condition.

| Assumption | Your line | Mia’s line | Comparison |
|---|---:|---:|---|
| Penalty on the sum of absolute weights | 20 | 20 | Same formula |
| All updates in a group are equally informative | 29 | 29 | Same concern in both files. [Section 3.1](https://arxiv.org/pdf/1604.06498v3#page=10) criticizes this assumption of the older method. |
| Shrinkage is proportional to feature density | 95 | 89 | Identical wording |
| Average number of nonzero features | 66 | 68 | Related only. Mia adds that the average is bounded. |

Your list emphasizes tuning choices and thresholds. Mia’s includes accurate counters, a fixed training order and a bound on the gradient. Some differences come from where the pipeline puts a fact. For example, the requirement that α be positive is a standalone assumption in your file (line 75) and a qualification to Mia’s update-count claim (line 477). In the `origin` field, your ledger calls 10 assumptions explicit and Mia’s calls two explicit. Within each file, `origin` and `status` disagree on whether an assumption is explicit in 2 of 12 and 6 of 12 entries, respectively.

### What did the review step catch?

| Recorded decision | Yours | Mia’s |
|---|---:|---:|
| Downgraded | 5 | 0 |
| Narrowed | 4 | 1 |
| Upheld | 4 | 6 |
| Open | 2 | 3 |
| **Total challenges** | **15** | **10** |

Among the 14 close claim pairs, the reviews challenged both entries in three pairs, one entry in three pairs, and neither entry in eight pairs. Only one of the three shared reviews has the same recorded resolution.

| Shared review subject | Your review | Mia’s review |
|---|---|---|
| Does the abstract support the description of the method? | `claim_downgraded` (line 772) | `upheld_claim` (line 707) |
| Is there evidence that retaining counts helps rarely observed features? | `claim_narrowed` (line 909) | `open` (line 798) |
| Does Figure 3 support the claim about feature density? | `claim_narrowed` (line 950) | `claim_narrowed` (line 840) |

The first pair ends at `ASSERTED` in both files despite different review decisions. The review label alone does not tell us whether a claim changed. Both ledgers also leave the author-question list empty despite their open reviews.

### What reaches the practical summary?

The two transfer cards start at lines 985 and 850. Both contain five suggested diagnostics, yet they recommend different stability measures. Your six validation checks label assumptions `PROVEN` even though the underlying entries are marked `ASSUMED_EXPLICIT`. Mia’s first validation check reverses the inequality in her own Lemma 2 entry and in [Equation (14)](https://arxiv.org/pdf/1604.06498v3#page=21). A pipeline can therefore lose accuracy even when it starts from a correct entry.

## What this says about the pipeline

I would use either output to locate the main ideas and use both together to find omissions. **I would verify the formula, assumptions and supporting passage before using a claim to implement or evaluate the method.** For example, a reader using your diagnostic list would compute agreement between rankings of weights. A reader using Mia’s would compare sets of selected features. Even with the same training results, those are different experiments.

This is one paper and two outputs. The matching metadata cannot establish identical prompts, source preprocessing, random settings or later edits. These percentages describe this pair. They cannot estimate how often a future run will agree or establish that either ledger is more accurate overall.

For the next comparison, I would keep the exact inputs and settings, repeat the extraction several times, and record which runs recover each of the seven decisions above correctly. Check the paper’s formula, the authors’ implementation and the transfer card separately. That would distinguish an error repeated consistently from a decision that changes between runs.

---

## Appendix · Claim pairings

Use the line numbers to inspect the original YAML files. **Bold labels** differ within a row. The three tables use each claim at most once. The first table supplies the 14 close pairs. All tables together supply the 28 broader pairs.

### Same main claim

| Your line | Mia’s line | Comparison | Your label | Mia’s label |
|---:|---:|---|---|---|
| 130 | 129 | The method combines adaptive shrinkage and stability selection. | ASSERTED | ASSERTED |
| 143 | 142 | Favorable accuracy, sparsity and stability against the original method. Identical text. | ASSERTED | ASSERTED |
| 210 | 177 | The rejection rate changes over time to balance exploration and use of selected features. | ASSERTED | ASSERTED |
| 244 | 223 | Greater sparsity and stability in Figure 1. Your record specifies lower variance. | SHOWN | SHOWN |
| 279 | 239 | Using information about each feature reduces bias from shrinkage. | **ASSERTED** | **PROVEN** |
| 345 | 256 | Stability selection improves convergence. Both source records point to the lower bound in Lemma 1. | PROVEN | PROVEN |
| 466 | 395 | Expected squared error under informative versus uniform shrinkage in Lemma 2. Your qualifier doubts the result. | **ASSERTED** | **PROVEN** |
| 482 | 413 | Theorem 1 bounds expected regret under the stated assumptions and a high threshold. | **ASSERTED** | **PROVEN** |
| 495 | 458 | Accumulating counts helps estimate selection for rarely observed features. Your record adds possible downstream benefits. | ASSERTED | ASSERTED |
| 560 | 539 | Five classification datasets, their maximum dimension and preprocessing. Your record adds baselines, Mia’s adds training passes. | SHOWN | SHOWN |
| 620 | 596 | The proposed method generally makes the selected features more consistent across data orderings. | SHOWN | SHOWN |
| 634 | 566 | The distribution among selected features is roughly uniform. The source quotes match, though Mia’s text is stronger. | SHOWN | SHOWN |
| 645 | 580 | Figure 3 suggests no preference for a particular feature density. Both qualify the visual evidence. | **ASSERTED** | **SHOWN** |
| 688 | 617 | The same first-step squared-error inequality in the proof of Lemma 2. The descriptions of the vectors differ. | PROVEN | PROVEN |

### Related topic with a different scope or explanation

| Your line | Mia’s line | Comparison | Your label | Mia’s label |
|---:|---:|---|---|---|
| 154 | 153 | Low cost and steady convergence. Your qualifier limits this to the stabilized method. | ASSERTED | ASSERTED |
| 169 | 348 | A tighter regret bound versus a bound that excludes the adaptive schedule. | **PROVEN** | **ASSERTED** |
| 195 | 444 | Your entry says linear cost per update. Mia writes `O(d log d)`. [Section 4](https://arxiv.org/pdf/1604.06498v3#page=23) distinguishes ordinary updates from periodic removal of features. | ASSERTED | ASSERTED |
| 228 | 194 | The baseline threshold operation versus the reason for introducing it. Mia mentions it in a qualifier. | ASSERTED | ASSERTED |
| 269 | 288 | A changing rejection rate affects frequency and stability versus removal efficiency. | **ASSERTED** | **SHOWN** |
| 289 | 272 | Less variation in weights, attributed to different parts of the algorithm. | **ASSERTED** | **SHOWN** |
| 387 | 329 | A high initial rate produces early sparsity. Your ledger adds faster convergence and Mia’s adds wider exploration. | **ASSERTED** | **SHOWN** |
| 405 | 360 | Which sign to choose for the rate versus a general recommendation to tune it. | **SHOWN** | **ASSERTED** |
| 452 | 379 | Lemma 1 concerns distance in your text and squared distance under explicit conditions in Mia’s. | **ASSERTED** | **PROVEN** |
| 728 | 685 | The loss bound near Equation (37) versus the proof step used to reach it. | PROVEN | PROVEN |

### Different formulas or directions

| Your line | Mia’s line | Comparison | Your label | Mia’s label |
|---:|---:|---|---|---|
| 362 | 304 | The smallest qualifying threshold versus the upper limit in Equation (11). | **PROVEN** | **ASSERTED** |
| 376 | 315 | Your wording suggests the rate falls when the retained fraction rises. Mia’s suggests it falls when that fraction falls. | **PROVEN** | **ASSERTED** |
| 527 | 477 | Incompatible update formulas under the same evidence label. | PROVEN | PROVEN |
| 749 | 657 | Your entry squares the difference in feature counts. Mia squares the multiplier, consistent on this point with [Equation (15)](https://arxiv.org/pdf/1604.06498v3#page=22). | PROVEN | PROVEN |

### Entries without a separate partner

- **Your ledger, 15 claims.** Lines 184, 255, 300, 315, 329, 421, 437, 511, 540, 578, 592, 606, 659, 675, 705. Examples include the parallel speedup claim, baseline settings and the separate Equation (16) rule.
- **Mia’s ledger, nine claims.** Lines 163, 209, 430, 495, 511, 525, 551, 638, 669. Examples include Corollary 1, standalone entries about the stability measure and a separate normalization claim.

Some of these are covered within a broader entry in the other ledger. For example, Mia’s standalone normalization claim at line 551 is included in the qualification to your experiment description at line 560. The counts measure one-to-one coverage. They should not be read as counts of entirely new ideas.
