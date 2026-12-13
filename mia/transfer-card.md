# Transfer card: Stabilized Sparse Online Learning for Sparse Data

A summary of the method with the paper's notation stripped out, for deciding whether it transfers to a new problem. Every line points back to a ledger id.

## Mechanism

Stabilized truncated SGD adds an adaptive soft‑threshold (gravity) and a stability‑selection step to standard truncated SGD, reducing bias from uniform truncation and improving sparsity [C-DESIGN-STA_TRUNC_SGD, C-EMPIRICAL-STABILITY_SPARSE]. It leverages informative truncation (using per‑feature counters) and adaptive burst sizes to focus updates on well‑supported features, yielding provable regret and convergence improvements [C-THM-LEMMA2_INFORMATIVE_TRUNCATION, C-DESIGN-ADAPTIVE_BURST_SIZE].

## What you must have

- initial weight vector and learning rate schedule (η=√1/T) [C-THEOREM-COROLLARY1]
- feature‑wise update counters that correctly track informative updates [A-IMPLICIT-COUNTER_ACCURACY, C-THM-LEMMA2_INFORMATIVE_TRUNCATION]
- adaptive gravity parameters (g0, β, γ) satisfying the supremum condition in eq. (11) [A-IMPLICIT-ADAPTIVE_GRAVITY, C-DESIGN-ADAPTIVE_GRAVITY]
- burst size K_s computed per stage via K_s = K_0 log(1/α)^{d_{s‑1}} [C-DESIGN-ADAPTIVE_BURST_SIZE]
- data presented in a fixed order with bounded average non‑zero entries per sample [A-IMPLICIT-AVERAGE_NONZERO_ENTRIES, A-IMPLICIT-TRAINING_DATA_ORDERING]

## Invariants

- the L1 regularization form ψ(w)=g||w||₁ must remain unchanged [A-IMPLICIT-L1_REGULARIZATION]
- the gradient norm bound ∥∇L∥² ≤ A L + B must hold throughout training [A-IMPLICIT-GRADIENT_NORM_BOUND]
- feature‑wise counters must continue to reflect only informative updates within each burst [A-IMPLICIT-COUNTER_ACCURACY]
- the adaptive gravity schedule must keep the target rejection rate β achievable via eq. (11) [A-IMPLICIT-ADAPTIVE_GRAVITY]
- burst size adaptation must not violate the lower‑bound convergence guarantee of Theorem 1 [A-IMPLICIT-ADAPTIVE_BURST_SIZE]

## Go / no-go gate

- verify that the informative truncation bound holds: E||w̄₁−w*||² ≤ E||ŵ₁−w*||² [C-THM-LEMMA2_INFORMATIVE_TRUNCATION, PROVEN]
- check that the adaptive gravity parameters satisfy the supremum condition (eq. 11) [C-DESIGN-ADAPTIVE_GRAVITY, ASSERTED]
- ensure the burst‑size formula yields K_s ≥ K₀ and respects the logarithmic growth [C-DESIGN-ADAPTIVE_BURST_SIZE, PROVEN]
- confirm the stability‑selection step improves Cohen’s κ above baseline [C-DESIGN-COHENS_KAPPA_STABILITY, SHOWN]
- run a small pilot to see regret follows O(T) as per Corollary 1 [C-THEOREM-COROLLARY1, PROVEN]

## Expected gain

The expected regret improves to O(T) (from the generic O(√T) bound) as shown in Theorem C‑THEOREM‑COROLLARY1, status PROVEN.

## Known failure regimes

- if counters are inaccurate, informative truncation may degrade to uniform truncation [ASSERTED]
- over‑aggressive gravity annealing can increase rejection rate, harming convergence [ASSERTED]
- non‑heterogeneous sparsity violating A‑IMPLICIT‑HETEROGENEOUS‑SPARSITY may reduce stability gains [ASSERTED]
- burst size too small breaks the lower‑bound improvement guarantee [ASSERTED]
- violating the gradient norm bound leads to loss of the regret guarantee [ASSERTED]

## Diagnostics to run

- measure feature‑selection stability via Cohen’s κ and compare to baseline [C-EMPIRICAL-STABILITY_MEASURE, SHOWN]
- track regret over iterations and verify O(T) scaling [C-THEOREM-COROLLARY1, PROVEN]
- monitor the distribution of per‑feature gravity to ensure informative truncation bias reduction [C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS, PROVEN]
- record sparsity level per stage to confirm adaptive burst size reduces erroneous truncation [C-DESIGN-ADAPTIVE_BURST_SIZE, PROVEN]
- evaluate variance of weight estimates to confirm stability selection effect [C-EMPIRICAL-REDUCED_VARIANCE, SHOWN]

## Load-bearing assumptions

| id | assumption | origin | testable |
|---|---|---|---|
| A-IMPLICIT-HETEROGENEOUS_SPARSITY | Feature sparsity is heterogeneous across dimensions in high‑dimensional sparse data. | implicit | domain_argument_only |
| A-IMPLICIT-L1_REGULARIZATION | The regularization term Ψ(w) is specifically the L1 norm scaled by a parameter g, i.e., Ψ(w) = g||w||1. | explicit | structural_check |
| A-IMPLICIT-EQUIVALENT_INFORMATION | The K SGD updates in a burst are equally informative. | implicit | domain_argument_only |
| A-IMPLICIT-COUNTER_ACCURACY | The counter vector \tilde{k} correctly counts the number of informative updates for each feature within a burst. | implicit | structural_check |
| A-MILD-ASSUMPTIONS | The data satisfy mild regularity conditions that allow a lower bound on expected convergence improvement when stability selection is employed. | implicit | domain_argument_only |
| A-IMPLICIT-ADAPTIVE_GRAVITY | Adaptive gravity scheme can be tuned to achieve a target rejection rate β via equation (11). | implicit | structural_check |
| A-IMPLICIT-AVERAGE_NONZERO_ENTRIES | The input features have a bounded average number of nonzero entries per sample | implicit | from_data |
| A-IMPLICIT-ADAPTIVE_BURST_SIZE | The burst size K can be adaptively increased over stages without invalidating the convergence guarantees of Theorem 1. | implicit | domain_argument_only |
| A-IMPLICIT-SHRINKAGE_PROPORTIONALITY | The amount of shrinkage applied to a feature should be approximately proportional to its data density. | implicit | domain_argument_only |
| A-IMPLICIT-TRAINING_DATA_ORDERING | The training data are presented in a single fixed ordering during learning. | implicit | structural_check |
| A-IMPLICIT-LINEAR_MODEL | The model is a linear prediction model where the gradient is δt = G(f_{w_{t-1}}(x_t))x_t. | explicit | structural_check |
| A-IMPLICIT-GRADIENT_NORM_BOUND | For all t, the squared norm of the gradient satisfies \|∇w_{t-1} L(w_{t-1},z)\|^2 \le A L(w_{t-1},z) + B. | implicit | domain_argument_only |

## What is established vs not

| status | claims |
|---|---|
| PROVEN | C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS, C-THEOREM-LOWER_BOUND_IMPROVEMENT, C-THM-LEMMA1_STABILIZATION_GAIN, C-THM-LEMMA2_INFORMATIVE_TRUNCATION, C-THM-REGRET_BOUND_ALG4, C-THEOREM-COROLLARY1, C-DESIGN-ADAPTIVE_BURST_SIZE, C-DESIGN-COHENS_KAPPA_STABILITY, C-THEOREM-LEMMA2_PROOF, C-THEOREM-LEMMA2_INFORMATIVE_TRUNCATION, C-THEOREM-EXPECTED_LOSS_BOUND, C-EMPIRICAL-BOUND_TELESCOPING_SUM |
| SHOWN | C-EMPIRICAL-STABILITY_SPARSE, C-EMPIRICAL-REDUCED_VARIANCE, C-EMPIRICAL-REJECTION_RATE_ANNEALING, C-EMPIRICAL-INIT_HIGH_REJECTION, C-EMPIRICAL-SETUP, C-EMPIRICAL-STABILITY_MEASURE, C-EMPIRICAL-EXPERIMENT_SETUP, C-EMPIRICAL-INFORMATIVE_TRUNCATION_JUSTIFICATION, C-EMPIRICAL-UNIFORM_SPARSITY_DISTRIBUTION, C-EMPIRICAL-STABILITY_SUPERIORITY |
| ASSERTED | C-DESIGN-STA_TRUNC_SGD, C-EMPIRICAL-ADVANTAGE, C-THEOREM-SGD_CONVERGENCE, C-DESIGN-STABILIZED_TRUNC_SGD, C-DESIGN-REJECTION_RATE_ANNEALING, C-DESIGN-TRUNCATED_SGD_BASELINE, C-DESIGN-INFORMATIVE_TRUNCATION, C-DESIGN-ADAPTIVE_GRAVITY, C-DESIGN-REJECTION_RATE_ANNEALING_FUNCTION, C-THEOREM-REGRET_BOUND_STABILIZED_SGD, C-DESIGN-ADAPTIVE_GRAVITY_TUNING, C-DESIGN-COMPUTATIONAL_COMPLEXITY, C-DESIGN-ACCUMULATED_COUNTER_IMPROVEMENT, C-DESIGN-DATA_NORMALIZATION, C-DESIGN-GRAVITY_SCHEDULE |
