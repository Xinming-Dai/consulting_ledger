# Audrey's reproduction workspace

audrey's output.

the directory [transfer-kit] contains the transfer-kit produced by the ledger lab process. the [five-claims] directory contains the GPT output uploading the transfer-kit and running /reproduce-a-result.

## Audrey's individual reflection

### What worked

Uploaded the transfer kit to ChatGPT and ran `/reproduce-a-result`.

Initially chose to reproduce the first result to see what happened, then progressed to doing the others. 

*"Which result should I reproduce from method_digest.md? I recommend the first because the digest gives its formula, though it leaves rounding open."*

*Reponse: Number of updates between rounds of weight reduction (C-DESIGN-AdaptiveBurstSize)*

GPT table (after all runs) of the summarized results given below.

| Function | Matched | Differed | Unscored | Overall assessment |
|---|---:|---:|---:|---|
| Number of updates between weight reductions | 0 | 0 | 9 | Insufficient |
| Soft thresholding | 6 | 0 | 2 | Partially reproducible |
| Adjustment of the rejection rate | 2 | 6 | 1 | Insufficient |
| Selection of the weight reduction threshold | 0 | 5 | 5 | Insufficient |
| Feature selection probability | 3 | 0 | 6 | Partially reproducible |
| **Total** | **11** | **11** | **23** | |

Directory containing full output in [five-claims](https://github.com/Xinming-Dai/consulting_ledger/tree/main/audrey/five-claims) and [dexter-run](https://github.com/Xinming-Dai/consulting_ledger/tree/main/audrey/dexter-run).


### What did not work

The most concerning finding was that the ledger could confidently communicate mathematically incorrect information. For example, the formula determining the number of updates between weight reductions was labeled `PROVEN`, despite contradicting the formula presented on [pages 24–25 of the paper](https://arxiv.org/pdf/1604.06498v3#page=24). The ledger also omitted a necessary input, the original number of features, preventing all nine initial test cases from being scored.

After consulting the paper and the authors' code, the agent implemented the corrected formula in a separate file. This implementation matched the authors' calculations in all 16 additional comparisons. Although these results were excluded from the original reproduction score, they demonstrated how substantially an inaccurate ledger entry could affect reproducibility.
