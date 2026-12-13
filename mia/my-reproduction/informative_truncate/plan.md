# Plan: informative truncation of one burst

Written from `method_digest.md`, `code-map.md` and `source.json` only. Paper and authors' code not opened.

## Signature

```python
informative_truncate(w, counters, g0, eta) -> numpy array (same length as w)
```

- `w`: weight vector at the end of a burst (length d).
- `counters`: the per-feature counter k̃ = number of informative updates the feature received in this burst (length d, integers >= 0, each <= K).
- `g0`: base gravity (>= 0).
- `eta`: learning rate (>= 0).
- Returns the truncated weight vector.

## Requirements

| # | Requirement | Ledger id | Status |
|---|---|---|---|
| R1 | Gravity is feature-specific and proportional to the feature's counter: G_j = eta * g0 * k̃_j. | C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS | PROVEN |
| R2 | The base amount at a truncation step is eta * g0 (gravity schedule: g_t = eta * g0 when t/K is an integer, else 0). Uniform truncation is the special case k̃_j = K for every j (Lemma 2 compares "informative (k̃1)" with "uniform (K)"). | C-DESIGN-GRAVITY_SCHEDULE; C-THM-LEMMA2_INFORMATIVE_TRUNCATION | ASSERTED; PROVEN |
| R3 | Truncation is a soft-threshold on each weight: w_j -> sign(w_j) * max(|w_j| - G_j, 0). | C-DESIGN-STA_TRUNC_SGD ("adaptive soft-threshold (gravity)") | ASSERTED; formula itself is NOT in the digest, see gaps.md G1 |
| R4 | A feature with counter 0 is not changed. (Follows from R1: gravity proportional to 0 is 0.) | C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS | PROVEN |
| R5 | The L1 penalty only: Psi(w) = g * ||w||_1, so the shrink is a soft-threshold, not an L2 or elastic-net shrink. | A-IMPLICIT-L1_REGULARIZATION | explicit |
| R6 | Counters above K are outside the method's guarantees ("if the counter is inaccurate or exceeds K"). The function does not check this: K is not an input. | C-THM-LEMMA2_INFORMATIVE_TRUNCATION | PROVEN |
| R7 | Input checks: w and counters must have the same length; counters, g0, eta must be >= 0. | none | not in the ledger, see gaps.md G5 |

## Out of scope

Stabilization / purging threshold pi0, the adaptive burst size K_s, adaptive gravity (equation 11), rejection-rate annealing (equation 12), Cohen's kappa, and how the counters are accumulated across stages (kappa_s, b_s). The function takes the counters as given.
