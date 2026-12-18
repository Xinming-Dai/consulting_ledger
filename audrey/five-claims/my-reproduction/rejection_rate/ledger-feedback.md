# Changing the rejection rate

`C-DESIGN-AnnealingFunction` · 9 cases · 2 matched · 6 differed · 1 unscored

| What failed or was unclear | What went wrong | Ledger ID | Likely cause |
|---|---|---|---|
| Six finite differences | The digest names Equation (12) but provides neither branch. The chosen curve differs from the authors’ calculation. | `C-DESIGN-AnnealingFunction` | missing from the ledger |
| Zero or negative rates | The zero-γ branch gives an undefined R result. One finite endpoint is below zero. The printed and implemented rules differ. | `A-DESIGN-TargetRejectionRate` | different convention |

**Insufficient.** The digest gives no equation for the curve. The frozen writer chose one decreasing curve using the fraction excluded. The cases start with eight features. The comparison converted that fraction to a retained count for the original [hinge](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L42-L50) and [logistic](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_logistic.R#L41-L49) functions. The last numeric column independently evaluates [Equation (12)](https://arxiv.org/pdf/1604.06498#page=17) with the printed definition of the retained fraction.

| Case | Retained | Initial rate | γ | Frozen | Both R files | Printed Eq. (12) | R result |
|---|---:|---:|---:|---:|---:|---:|---|
| `excluded_0` | 8 | 0.8 | 1 | 0.8000 | 0.8000 | 0.0000 | Match |
| `excluded_2` | 6 | 0.8 | 1 | 0.4197 | 0.5311 | 0.1572 | Differs |
| `excluded_4` | 4 | 0.8 | 1 | 0.2152 | 0.3013 | 0.3381 | Differs |
| `excluded_6` | 2 | 0.8 | 1 | 0.0874 | 0.1020 | 0.5495 | Differs |
| `excluded_8` | 0 | 0.8 | 1 | 0.0000 | −0.0736 | 0.8000 | Differs |
| `gamma_negative` | 4 | 0.8 | −1 | 0.5848 | 0.4680 | 0.4680 | Differs |
| `gamma_zero` | 4 | 0.8 | 0 | 0.4000 | Undefined | 0.4000 | — |
| `beta0_zero` | 6 | 0 | −1 | 0.0000 | 0.0000 | 0.0000 | Match |
| `beta0_one` | 2 | 1 | −1 | 0.4754 | 0.3219 | 0.8074 | Differs |

**What explains the misses.** The frozen curve differs from both published branches. The R code also differs from the paper. For a positive γ, R uses the excluded fraction where the printed equation uses the retained fraction. R multiplies only the first term by the initial rate. The printed equation multiplies both terms. For a negative γ, R uses the retained fraction inside the logarithm where the paper uses the excluded fraction. At γ = 0, R divides zero by zero. The paper specifies a linear rule. The negative R result when all features are excluded is finite, so it counted as a mismatch. It falls outside the stated probability range. This is a test of the helper at its endpoint, not evidence that training reaches that state.

**Ledger change.** Replace the ellipsis in `C-DESIGN-AnnealingFunction` with the two printed branches and define the fraction and its direction. Cite §3.3. Add a separate implementation note under `A-DESIGN-TargetRejectionRate` on the zero and negative outputs. `A-ANNEALING-Rate-Choice` describes empirical preferences for the sign of γ without determining a curve. The exact formula is **missing from the ledger**, and the paper and code use **different conventions**. The [later Python translation](after-the-freeze.py) matched all eight finite R results and identified the undefined case. [Full values](values.json)

[Function report](report.md) · [All five claims](../../report.md)
