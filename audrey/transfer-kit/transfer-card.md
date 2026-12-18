# Transfer card: Stabilized Sparse Online Learning for Sparse Data

A summary of the method with the paper's notation stripped out, for deciding whether it transfers to a new problem. Every line points back to a ledger id.

## Mechanism

The stabilized truncated stochastic gradient descent algorithm applies adaptive soft‑thresholding and stability selection to the weight vector every K iterations, using a rejection‑rate annealing schedule to control the frequency of truncation.  This reduces bias and variance in feature selection, yielding tighter regret bounds and faster convergence on sparse high‑dimensional data.

## What you must have

- initial weight vector w₀
- learning rate schedule η_t
- initial rejection rate β₀
- annealing rate γ
- burst size K₀
- gravity parameter q_t (or adaptive g_{0,s})
- purging threshold π₀
- feature sparsity statistics d

## Invariants

- sparsity level of w̃ remains bounded by target β_s
- soft‑threshold operator T preserves L1 regularization structure
- rejection‑rate annealing φ(ds;β₀,γ) decreases monotonically with sparsity
- burst size K_s updates according to K₀ log(1+α d_{s-1})
- gravity g_{0,s} is the smallest non‑negative value satisfying p̂_s(g₀)≤β_s
- weight updates remain linear in number of nonzero features

## Go / no-go gate

- check that π₀ satisfies A-DESIGN-HighPurgingThreshold [PROVEN]
- verify β_s∈[0,1] per A-DESIGN-TargetRejectionRate [PROVEN]
- ensure γ chosen per A-ANNEALING-Rate-Choice [PROVEN]
- confirm K₀>0 and α>0 per A-DESIGN-AlphaPositive [PROVEN]
- validate that q_t>d* per A-DESIGN-Assumption3 [PROVEN]
- confirm L1 regularization term Ψ(w)=g||w||₁ per A-DESIGN-L1Reg [PROVEN]

## Expected gain

Expected cumulative loss plus regularization is bounded by the optimal loss plus a stability penalty term, as shown in C-THEOREM-2-RegretBound [PROVEN]; the bound is tighter than the original truncated gradient algorithm.

## Known failure regimes

- datasets with extremely low sparsity where rejection‑rate annealing may over‑truncate
- very large feature dimensions exceeding memory limits for storing stability counts
- settings where gravity parameter g_{0,s} cannot be computed due to insufficient data density

## Diagnostics to run

- run C-EMPIRICAL-ImprovedPerformance to compare test error against baseline
- measure Kendall‑tau stability via A-EMPIRICAL-StabilityMetric
- monitor rejection rate φ(ds;β₀,γ) over stages to ensure monotonic decrease
- check L2 distance between w̃ and ŵ to confirm C-DESIGN-ImprovedStabilityBound [PROVEN]
- profile per‑iteration time to verify linearity in nonzero features per C-DESIGN-ComputationalComplexity [ASSERTED]

## Load-bearing assumptions

| id | assumption | origin | testable |
|---|---|---|---|
| A-DESIGN-InfoQuant | The amount of information available in each feature can be quantified to adapt the shrinkage. | explicit | from_data |
| A-DESIGN-L1Reg | The regularization term is L1, defined as Ψ(w) = g||w||1, where g is a regularizing parameter. | explicit | structural_check |
| A-DESIGN-EqualInfo | The K SGD updates in a burst are equally informative for determining the truncation threshold. | implicit | domain_argument_only |
| A-DESIGN-TargetRejectionRate | The target rejection rate β_s is defined to lie in the interval [0,1] for every stage s. | explicit | from_data |
| A-ANNEALING-Rate-Choice | The annealing rate γ is selected to balance exploration and exploitation, with negative γ preferred for highly sparse data and positive γ for dense data. | explicit | structural_check |
| A-DESIGN-HighPurgingThreshold | The purging threshold π0 is sufficiently large such that π0 ∈ 2^{1}+2p(q g−d*) , 1. | explicit | structural_check |
| A-DESIGN-AvgNonzero | The input features have on average d nonzero entries per example | explicit | from_data |
| A-DESIGN-AlphaPositive | The tuning parameter α is positive and adjusts the annealing rate of the truncation frequency. | explicit | domain_argument_only |
| A-EMPIRICAL-StabilityMetric | The stability of the algorithm is measured by the empirical average of the Kendall tau distance between weight vectors obtained from B=50 random permutations of the training data. | explicit | from_data |
| A-DESIGN-LinearShrinkageRelation | The amount of shrinkage applied to a feature should be approximately proportional to its data density. | implicit | from_data |
| A-DESIGN-Assumption1 | π0 is chosen sufficiently large such that π0 ∈ 2 + 2p(qg −d∗ ), ensuring C ≥ 0 in inequality (22). | explicit | domain_argument_only |
| A-DESIGN-Assumption3 | The gravity parameter q_t is greater than the sparsity level d* for all t = 1, ..., T. | explicit | structural_check |

## What is established vs not

| status | claims |
|---|---|
| PROVEN | C-DESIGN-ImprovedRegret, C-DESIGN-ParallelVarianceReduction, C-DESIGN-ImprovedConvergence, C-DESIGN-AdaptiveGravityScheme, C-DESIGN-AnnealingFunction, C-DESIGN-ModifiedSelectionProbability, C-DESIGN-AdaptiveBurstSize, C-DESIGN-ImprovedStabilityBound, C-DESIGN-NonNegativityIneq22, C-LEMMA-2-ErrorDifferenceNonNeg, C-THEOREM-1-StabilizedTruncationNonIncrease, C-THEOREM-2-RegretBound, C-DESIGN-StabilityPenalty |
| SHOWN | C-EMPIRICAL-ImprovedPerformance, C-EMPIRICAL-StabilityGain, C-DESIGN-ImprovedVariance, C-EMPIRICAL-AnnealingPreference, C-EMPIRICAL-AlgorithmStability, C-EMPIRICAL-ParallelEfficiency, C-EMPIRICAL-ExperimentalSetup, C-DESIGN-BaselineAlgorithms, C-EMPIRICAL-FeatureSelectionStability, C-DESIGN-UniformSparsityDistribution |
| ASSERTED | C-DESIGN-StabilizedTruncSGD, C-EMPIRICAL-NumExpFavorable, C-INTERP-SGD-Complexity, C-DESIGN-ComputationalComplexity, C-DESIGN-RejectionRate, C-DESIGN-SoftThresholding, C-DESIGN-InformativeTruncation, C-DESIGN-AnnealedRejectRate, C-DESIGN-InformativeTruncationBiasReduction, C-DESIGN-InformativeTruncationVariabilityReduction, C-DESIGN-InformativeTruncationEfficiency, C-DESIGN-InitHighRejectionRate, C-DESIGN-StabilizationGain, C-DESIGN-InformativeTruncationGain, C-DESIGN-RegretBound, C-DESIGN-AccumulatedCounterImprovement, C-DESIGN-AdaptiveBurstFasterConvergence, C-DESIGN-ImprovedPerformance, C-DESIGN-LinearShrinkageRelation, C-DESIGN-FeatureSelectionStability |
