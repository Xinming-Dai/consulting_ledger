# Erratum: corrections and code audit

This document corrects the generated ledger without overwriting it. `ledger.yaml` remains the original Ledger Lab artifact; this erratum is the project's reviewed amendment.

## 1. Adaptive burst-size formula

- **Affected item:** `C-DESIGN-ADAPTIVE_BURST_SIZE`
- **Problem:** The ledger states `K_s = K_0 log(1/alpha)^{d_{s-1}}` and marks it `PROVEN`.
- **Correction:** The paper-level formula is `K_s = ceil(K_0 · log(1 / (alpha · d_{s-1})))`. The released hinge implementation computes `ceiling(K_0 * log(p / (Theta * d_var)))` at `my-reproduction/authors-code/lib/stsgd_algorithm_hinge.R:234`, the corresponding scaled form.
- **Status change:** The original formula must not be treated as proven. Replace it with the corrected formula and retain a source/code check.

## 2. Gravity schedule and soft threshold

- **Affected item:** `C-DESIGN-GRAVITY_SCHEDULE` and the omission identified in `informative_truncate/gaps.md`.
- **Problem:** The ledger's schedule is self-referential and omits the operative soft-threshold formula.
- **Correction:** At a truncation step, the base gravity is `eta × g0`; the paper's informative version applies feature-specific gravity `eta × g0 × k_tilde_j`. The associated soft threshold is `sign(w_j) × max(|w_j| - gravity_j, 0)`.
- **Status change:** The original wording should be replaced, not merely annotated.

## 3. Paper-versus-code mismatch: informative truncation

- **Affected items:** `C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS`, `C-THM-LEMMA2_INFORMATIVE_TRUNCATION`, and `code-map.md`.
- **Paper-level behavior:** Per-feature gravity is proportional to an informative-update counter.
- **Released-code behavior:**
  - The stabilized hinge operator uses a single threshold equal to a quantile of `abs(v)` (`stsgd_algorithm_hinge.R:7–16`).
  - The hinge code records `b_nz_val` (`:134`, `:148`) but its final truncation still calls `soft_truncate_operator(v, beta_t)` (`:159`), not a counter-weighted operator.
  - The logistic truncated-gradient operator uses one scalar gravity `a` for every feature (`truncated_grad_logistic.R:7–21`).
- **Consequence:** The released code cannot score arbitrary per-feature counter cases. In the frozen function test, five cases are matches only in the uniform/zero-gravity special case, while five per-feature cases are correctly marked `not scored`.

## 4. Reproduction metric caveat

- **Affected artifact:** `my-reproduction/dexter-run/run_dexter.R` and the stabilized output.
- **Problem:** The released code reports the minimum test error over bursts and chains, selecting on the test set.
- **Correction:** Report this value as the authors' rule **and** report the final-burst alternative. Across 50 seeds, the values are 12.00% and 14.76%, respectively.

## Proposed question for the authors

Why does the released implementation use a quantile or uniform threshold rather than the paper's stated per-feature `g0 × k_tilde` informative-truncation rule? Is the code a different algorithm, an incomplete release, or a different notation/implementation of the same procedure?
