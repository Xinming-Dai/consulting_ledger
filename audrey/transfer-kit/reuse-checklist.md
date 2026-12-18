# Before you reuse: Stabilized Sparse Online Learning for Sparse Data

Built from the verified claim ledger. Every line ends with the ledger id it comes from, so you can look up the quote, the code line or the check behind it.

## 1. Check that these assumptions hold for you

- [ ] The amount of information available in each feature can be quantified to adapt the shrinkage. *(explicit in the paper; check it on your own data)* `A-DESIGN-InfoQuant`
- [ ] The regularization term is L1, defined as Ψ(w) = g||w||1, where g is a regularizing parameter. *(explicit in the paper; check your setup or pipeline for it)* `A-DESIGN-L1Reg`
- [ ] The K SGD updates in a burst are equally informative for determining the truncation threshold. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-DESIGN-EqualInfo`
- [ ] The target rejection rate β_s is defined to lie in the interval [0,1] for every stage s. *(explicit in the paper; check it on your own data)* `A-DESIGN-TargetRejectionRate`
- [ ] The annealing rate γ is selected to balance exploration and exploitation, with negative γ preferred for highly sparse data and positive γ for dense data. *(explicit in the paper; check your setup or pipeline for it)* `A-ANNEALING-Rate-Choice`
- [ ] The purging threshold π0 is sufficiently large such that π0 ∈ 2^{1}+2p(q g−d*) , 1. *(explicit in the paper; check your setup or pipeline for it)* `A-DESIGN-HighPurgingThreshold`
- [ ] The input features have on average d nonzero entries per example *(explicit in the paper; check it on your own data)* `A-DESIGN-AvgNonzero`
- [ ] The tuning parameter α is positive and adjusts the annealing rate of the truncation frequency. *(explicit in the paper; no test exists; argue it from what you know about your domain)* `A-DESIGN-AlphaPositive`
- [ ] The stability of the algorithm is measured by the empirical average of the Kendall tau distance between weight vectors obtained from B=50 random permutations of the training data. *(explicit in the paper; check it on your own data)* `A-EMPIRICAL-StabilityMetric`
- [ ] The amount of shrinkage applied to a feature should be approximately proportional to its data density. *(implicit in the paper; check it on your own data)* `A-DESIGN-LinearShrinkageRelation`
- [ ] π0 is chosen sufficiently large such that π0 ∈ 2 + 2p(qg −d∗ ), ensuring C ≥ 0 in inequality (22). *(explicit in the paper; no test exists; argue it from what you know about your domain)* `A-DESIGN-Assumption1`
- [ ] The gravity parameter q_t is greater than the sparsity level d* for all t = 1, ..., T. *(explicit in the paper; check your setup or pipeline for it)* `A-DESIGN-Assumption3`

## 2. Go / no-go gate

- [ ] check that π₀ satisfies A-DESIGN-HighPurgingThreshold [PROVEN]
- [ ] verify β_s∈[0,1] per A-DESIGN-TargetRejectionRate [PROVEN]
- [ ] ensure γ chosen per A-ANNEALING-Rate-Choice [PROVEN]
- [ ] confirm K₀>0 and α>0 per A-DESIGN-AlphaPositive [PROVEN]
- [ ] validate that q_t>d* per A-DESIGN-Assumption3 [PROVEN]
- [ ] confirm L1 regularization term Ψ(w)=g||w||₁ per A-DESIGN-L1Reg [PROVEN]

## 3. What you must have

- [ ] initial weight vector w₀
- [ ] learning rate schedule η_t
- [ ] initial rejection rate β₀
- [ ] annealing rate γ
- [ ] burst size K₀
- [ ] gravity parameter q_t (or adaptive g_{0,s})
- [ ] purging threshold π₀
- [ ] feature sparsity statistics d

## 4. What you can rely on

Established by a proof, the paper's own experiment, a passing check, or the code itself.

- **PROVEN** The stabilized truncated stochastic gradient descent algorithm achieves a tighter theoretical regret bound than the original truncated gradient algorithm, particularly when the target weight vector is sparse. `C-DESIGN-ImprovedRegret`
- **PROVEN** Using multiple parallel SGD paths (M processors) attenuates the dependence among weight updates and yields a more stable estimate of selection probability, thereby reducing variance. `C-DESIGN-ParallelVarianceReduction`
- **PROVEN** Employing stability selection yields an expected improvement in convergence rate of the truncated SGD algorithm. `C-DESIGN-ImprovedConvergence`
- **PROVEN** The adaptive base gravity g_{0,s}(β_s) is the smallest non‑negative g_0 such that the empirical truncation probability p̂_s(g_0) does not exceed the target rejection rate β_s. `C-DESIGN-AdaptiveGravityScheme`
- **PROVEN** The rejection‑rate annealing function φ(ds;β_0,γ) is defined by Eq. (12), decreasing monotonically with the sparsity level ds and controlled by the annealing rate γ. `C-DESIGN-AnnealingFunction`
- **PROVEN** The selection probability Π̂j,s is modified by incorporating carried‑over truncation counts and indicators, as defined in equation (16). `C-DESIGN-ModifiedSelectionProbability`
- **PROVEN** The burst size K_s is adaptively updated each stage according to K_s = K_0 log(1 + α d_{s-1}), where d_{s-1} is the size of the stable set at the previous stage. `C-DESIGN-AdaptiveBurstSize`
- **PROVEN** The stabilized weight vector w̃ obtained via stability selection has a smaller L2 distance to the true parameter w∗ than the non‑stabilized vector ŵ, i.e., ||ŵ−w∗||₂−||w̃−w∗||₂≥0. `C-DESIGN-ImprovedStabilityBound`
- **PROVEN** Inequality (22) is non‑negative when π0 is chosen as in Assumption 1. `C-DESIGN-NonNegativityIneq22`
- **PROVEN** For the first update, the squared‑error difference ||w̄₁−w*||²−||ŵ₁−w*||² is non‑negative. `C-LEMMA-2-ErrorDifferenceNonNeg`
- **PROVEN** At any truncation step t, the stabilized weight vector w̃ₜ does not increase the squared error relative to the optimal weight w*. `C-THEOREM-1-StabilizedTruncationNonIncrease`
- **PROVEN** The expected cumulative loss plus a regularization term is bounded by the optimal loss, initial distance, and a stability penalty term involving the difference in stable feature set sizes. `C-THEOREM-2-RegretBound`
- **SHOWN** In empirical evaluations, the stabilized truncated SGD algorithm outperforms baseline sparse online learning methods in terms of both prediction accuracy and sparsity of the learned weight vector. `C-EMPIRICAL-ImprovedPerformance`
- **SHOWN** Stabilized truncated SGD attains higher sparsity and lower variance in the weight vector than standard truncated SGD on high‑dimensional sparse data. `C-EMPIRICAL-StabilityGain`
- **SHOWN** The stabilized truncated SGD algorithm attains lower standard deviation of test errors than the other methods, indicating higher stability under random permutations. `C-DESIGN-ImprovedVariance`
- …and 7 more in the ledger.

## 5. Treat with care

Stated without support, contested, or weakened by a challenge.

- **ASSERTED** We introduce a stabilized truncated stochastic gradient descent algorithm with adaptive soft‑thresholding and stability selection. *(claim downgraded: No supporting evidence found in the paper or code; claim remains asserted but unsubstantiated.)* `C-DESIGN-StabilizedTruncSGD`
- **ASSERTED** Numerical experiments show that the proposed algorithm compares favorably with the original truncated gradient SGD in prediction accuracy, achieving better sparsity and stability. `C-EMPIRICAL-NumExpFavorable`
- **ASSERTED** Stochastic gradient descent enjoys exceptionally low computational complexity while attaining steady convergence under mild conditions. *(claim downgraded: Scope limited to the stabilized truncated SGD variant discussed in the paper.)* `C-INTERP-SGD-Complexity`
- **ASSERTED** The computational complexity per iteration of the stabilized truncated SGD algorithm remains linear in the number of nonzero features, matching that of standard truncated gradient methods. `C-DESIGN-ComputationalComplexity`
- **ASSERTED** A novel hyperparameter, rejection rate, is introduced and gradually annealed to balance exploration of sparse feature combinations and exploitation of selected features. *(claim downgraded: Design claim remains asserted but the annealing schedule is unspecified; qualifier added.)* `C-DESIGN-RejectionRate`
- **ASSERTED** Sparsity is induced by subjecting the SGD weight vector to a soft-threshold operator T with a gravity parameter g every K iterations. `C-DESIGN-SoftThresholding`
- **ASSERTED** The algorithm’s informative truncation with adaptive gravity and stability selection reduces feature selection variance and improves robustness to sparsity. *(claim downgraded: No empirical or theoretical evidence provided; claim remains asserted but unsubstantiated.)* `C-DESIGN-InformativeTruncation`
- **ASSERTED** Using an annealed reject rate reduces the frequency of truncation, improving sparsity and stability on sparse inputs. `C-DESIGN-AnnealedRejectRate`
- **ASSERTED** Informative truncation reduces truncation bias caused by feature sparsity heterogeneity. `C-DESIGN-InformativeTruncationBiasReduction`
- **ASSERTED** Informative truncation reduces variability in the resulting sparse weight vector during training. `C-DESIGN-InformativeTruncationVariabilityReduction`
- **ASSERTED** Informative truncation is computationally efficient and avoids data pre‑processing for locating sparse entries. `C-DESIGN-InformativeTruncationEfficiency`
- **ASSERTED** Initializing the algorithm with a high rejection rate encourages early sparsity, allowing rapid reduction of irrelevant features and faster convergence. `C-DESIGN-InitHighRejectionRate`
- **ASSERTED** Stabilization yields a positive lower bound on the expected difference between distances of non‑stabilized and stabilized weight vectors to w*. *(open: not settled in this round)* `C-DESIGN-StabilizationGain`
- **ASSERTED** Informative truncation provides a non‑negative expected improvement in squared error over uniform gravity under Assumption 3. *(claim narrowed: Added qualifier indicating that the non‑negative improvement is conjectural pending formal expectation analysis.)* `C-DESIGN-InformativeTruncationGain`
- **ASSERTED** Under Assumptions 1‑3 and a sufficiently large purging threshold, the expected regret of Algorithm 4 is bounded above as stated in Theorem 1. `C-DESIGN-RegretBound`
- **ASSERTED** Using accumulated counters κs and bs across stages improves selection probability estimation for scarce features, leading to more accurate sparse learning and steadier convergence. *(claim narrowed: Qualifier changed to indicate the benefit is a proposed advantage rather than demonstrated.)* `C-DESIGN-AccumulatedCounterImprovement`
- **ASSERTED** Increasing the burst size K_s in later stages reduces erroneous truncation and facilitates faster convergence of the algorithm. `C-DESIGN-AdaptiveBurstFasterConvergence`
- **ASSERTED** The proposed algorithm achieves favorable prediction accuracy and feature selection compared to the original truncated gradient algorithm. *(claim downgraded: Status changed from SHOWN to ASSERTED because no empirical evidence is provided.)* `C-DESIGN-ImprovedPerformance`
- **ASSERTED** Shrinkage magnitude should be proportional to feature data density. *(open: not settled in this round)* `C-DESIGN-LinearShrinkageRelation`
- **ASSERTED** The proposed algorithm does not exhibit a pre‑exposed preference towards any density level in feature selection. *(claim narrowed: The claim is retained but qualified as a qualitative observation only; no quantitative evidence is provided.)* `C-DESIGN-FeatureSelectionStability`
- **PROVEN** The regret bound includes a negative penalty term proportional to the sum of squared differences between the estimated stable feature set size and the true stable feature set size. *(claim narrowed: Added qualifier noting that the proportionality constant is unspecified in the paper.)* `C-DESIGN-StabilityPenalty`

## 8. After you run it

- [ ] run C-EMPIRICAL-ImprovedPerformance to compare test error against baseline
- [ ] measure Kendall‑tau stability via A-EMPIRICAL-StabilityMetric
- [ ] monitor rejection rate φ(ds;β₀,γ) over stages to ensure monotonic decrease
- [ ] check L2 distance between w̃ and ŵ to confirm C-DESIGN-ImprovedStabilityBound [PROVEN]
- [ ] profile per‑iteration time to verify linearity in nonzero features per C-DESIGN-ComputationalComplexity [ASSERTED]
