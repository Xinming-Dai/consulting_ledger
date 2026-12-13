# Ledger feedback: informative_truncate

Frozen score: 5 of 5 scored cases match, 5 not scored (`score.json`). The 5 matches are all the uniform special case (all counters equal, or zero gravity). The 5 not-scored cases use per-feature gravity, the point of the method.

**Update after reading the paper (after the freeze).** I first suspected the ledger was wrong about informative truncation. The paper shows the ledger is right and the released code differs from the paper. Paper checks below come from the arXiv PDF text (Algorithm 2, appendix) unless marked unverified.

| what failed | what went wrong | ledger ids | likely cause |
|---|---|---|---|
| 5 of 10 cases not scored | The paper sets per-feature gravity g = g0·k̃ ("here we set g = g0 k̃", Section 3.1, Algorithm 2). The released code has no such function. `soft_truncate_operator2(v, a)` (lib/truncated_grad_logistic.R) applies one gravity to all features. `soft_truncate_operator(v, rej_rate)` (lib/stsgd_algorithm_hinge.R:7, logistic :6) thresholds at a quantile of \|v\|. The counter `b_nz_val` is computed but only used for selection statistics. | C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS (PROVEN) | **Code differs from the paper; the ledger is faithful to the paper but does not warn about it.** `code-map.md` says "No code facts were recorded", so the mismatch is invisible to someone working from the ledger. |
| Gap G1: the truncation formula | The ledger names "soft-threshold" but gives no formula. I used the standard one from general knowledge. The paper's T(w, g) (eq. 5) is the same, and it matched the authors' operator in all 5 scored cases. | C-DESIGN-STA_TRUNC_SGD, A-IMPLICIT-L1_REGULARIZATION | **Missing from the ledger** (general knowledge was enough, so the answer is at most "partly") |
| Gap G2: the gravity constant | Ledger text reads "g_{0,t} = η g_{0,t} if t/K is an integer", which refers to itself. The paper (appendix) has base gravity g0·η at a truncation step, and applied gravity g_t = k̃·(that). The ledger quote lost the g0. My inferred G_j = η·g0·k̃_j was right. | C-DESIGN-GRAVITY_SCHEDULE (ASSERTED) | **Ledger unclear** (garbled text and quote) |
| Gaps G3, G7: counters and signature | The ledger does not say how counters are defined or what the function's inputs are. In the paper, k̃ ← k̃ + 1(\|x_t\| > 0) within a burst. | C-DESIGN-ACCUMULATED_COUNTER_IMPROVEMENT, code-map | **Missing from the ledger** |
| Burst-size formula | Ledger: `K_s = K_0 log(1/alpha)^{d_{s-1}}`. Paper: `K_s = ceil(K_0 · log(1/(alpha · d_{s-1})))`. The ledger formula is wrong. The code (`K <- ceiling(K_0*log(p/(Theta*d_var)))`, stsgd_algorithm_hinge.R:234) matches the paper with alpha = Theta = 0.5 and d_s = d/p. | C-DESIGN-ADAPTIVE_BURST_SIZE (PROVEN) | **Ledger wrong** (and marked PROVEN) |
| Smaller ledger issue | The ledger digest says the annealing function is "defined in equation (12)". My subagent's reading of the HTML said there is no eq. (12), but the PDF text refers to "the rejection rate β in (12)". Not resolved; low priority. | C-DESIGN-REJECTION_RATE_ANNEALING_FUNCTION | Unverified |

## Ledger items to fix
- **C-DESIGN-ADAPTIVE_BURST_SIZE**: correct the formula to `ceil(K_0 · log(1/(alpha · d_{s-1})))`; the PROVEN status is not justified for the formula as written.
- **C-DESIGN-GRAVITY_SCHEDULE**: rewrite the garbled text and quote (base gravity g0·η at t/K integer, applied gravity k̃ times that).
- **Add a claim** with the soft-threshold formula T(w, g) (eq. 5).
- **Add code facts** (code-map): where truncation happens, and that the released code uses a quantile rejection rate, not g0·k̃.
- **Add a challenge or author question:** why the released code does not implement g = g0·k̃ (see `author_questions`, currently empty).
