# Method digest: Stabilized Sparse Online Learning for Sparse Data

*https://arxiv.org/abs/1604.06498 · code source/code/ @ `c80b634`*

Generated from the claim ledger. Every line ends with the ledger id it comes from and that item's status. Nothing here goes beyond the ledger.

## In brief

The stabilized truncated stochastic gradient descent algorithm applies adaptive soft‑thresholding and stability selection to the weight vector every K iterations, using a rejection‑rate annealing schedule to control the frequency of truncation. This reduces bias and variance in feature selection, yielding tighter regret bounds and faster convergence on sparse high‑dimensional data.

## How the method works

In the order the method runs.

- The adaptive base gravity g_{0,s}(β_s) is the smallest non‑negative g_0 such that the empirical truncation probability p̂_s(g_0) does not exceed the target rejection rate β_s. [C-DESIGN-AdaptiveGravityScheme, PROVEN]
- The rejection‑rate annealing function φ(ds;β_0,γ) is defined by Eq. (12), decreasing monotonically with the sparsity level ds and controlled by the annealing rate γ. [C-DESIGN-AnnealingFunction, PROVEN]
- The selection probability Π̂j,s is modified by incorporating carried‑over truncation counts and indicators, as defined in equation (16). [C-DESIGN-ModifiedSelectionProbability, PROVEN]
- The burst size K_s is adaptively updated each stage according to K_s = K_0 log(1 + α d_{s-1}), where d_{s-1} is the size of the stable set at the previous stage. [C-DESIGN-AdaptiveBurstSize, PROVEN]
- The baselines include Standard SGD, Truncated Gradient, Regularized Dual Averaging (RDA), and Forward Backward Splitting (FOBOS), with specific parameter settings for RDA (γ=5000, ρ=0.005) and FOBOS (L1 regularization). (RDA uses a running average of subgradients and a specific sparsity-enhancing parameter ρ. FOBOS alternates between gradient descent and proximal steps.) [C-DESIGN-BaselineAlgorithms, SHOWN]
- The proposed algorithm selects features with an approximately uniform distribution of sparsity levels. [C-DESIGN-UniformSparsityDistribution, SHOWN]
- The regret bound includes a negative penalty term proportional to the sum of squared differences between the estimated stable feature set size and the true stable feature set size. (The penalty is active only at specific time steps t where t/KnK is an integer. The proportionality constant of the penalty term is not explicitly defined in the paper.) [C-DESIGN-StabilityPenalty, PROVEN]

## Theory

- The stabilized truncated stochastic gradient descent algorithm achieves a tighter theoretical regret bound than the original truncated gradient algorithm, particularly when the target weight vector is sparse. [C-DESIGN-ImprovedRegret, PROVEN]
- Using multiple parallel SGD paths (M processors) attenuates the dependence among weight updates and yields a more stable estimate of selection probability, thereby reducing variance. [C-DESIGN-ParallelVarianceReduction, PROVEN]
- Employing stability selection yields an expected improvement in convergence rate of the truncated SGD algorithm. [C-DESIGN-ImprovedConvergence, PROVEN]
- The stabilized weight vector w̃ obtained via stability selection has a smaller L2 distance to the true parameter w∗ than the non‑stabilized vector ŵ, i.e., ||ŵ−w∗||₂−||w̃−w∗||₂≥0. [C-DESIGN-ImprovedStabilityBound, PROVEN]
- Inequality (22) is non‑negative when π0 is chosen as in Assumption 1. [C-DESIGN-NonNegativityIneq22, PROVEN]
- For the first update, the squared‑error difference ||w̄₁−w*||²−||ŵ₁−w*||² is non‑negative. [C-LEMMA-2-ErrorDifferenceNonNeg, PROVEN]
- At any truncation step t, the stabilized weight vector w̃ₜ does not increase the squared error relative to the optimal weight w*. [C-THEOREM-1-StabilizedTruncationNonIncrease, PROVEN]
- The expected cumulative loss plus a regularization term is bounded by the optimal loss, initial distance, and a stability penalty term involving the difference in stable feature set sizes. (The bound holds for the stabilized weight vector w_t defined in Algorithm 3.) [C-THEOREM-2-RegretBound, PROVEN]

## Results the method should reproduce

- In empirical evaluations, the stabilized truncated SGD algorithm outperforms baseline sparse online learning methods in terms of both prediction accuracy and sparsity of the learned weight vector. [C-EMPIRICAL-ImprovedPerformance, SHOWN]
- Stabilized truncated SGD attains higher sparsity and lower variance in the weight vector than standard truncated SGD on high‑dimensional sparse data. [C-EMPIRICAL-StabilityGain, SHOWN]
- The stabilized truncated SGD algorithm attains lower standard deviation of test errors than the other methods, indicating higher stability under random permutations. [C-DESIGN-ImprovedVariance, SHOWN]
- Empirical tuning results show that a negative annealing rate γ is preferred for highly sparse datasets, while a positive γ is chosen for dense datasets. [C-EMPIRICAL-AnnealingPreference, SHOWN]
- The stabilized truncated SGD algorithm converges reliably across datasets, as evidenced by consistent weight vector stability in experiments. [C-EMPIRICAL-AlgorithmStability, SHOWN]
- Parallel execution of the stabilized truncated SGD algorithm yields near-linear speedup with the number of workers M. [C-EMPIRICAL-ParallelEfficiency, SHOWN]
- The proposed algorithm is evaluated on five real-world classification datasets (RCV1, Dexter, Dorothea, Gisette, Arcene) with dimensions up to 100,000 features, comparing it against SGD, Truncated Gradient, RDA, and FOBOS. (Experiments use 70-30 random splits for training and validation, with features normalized to variance 1.) [C-EMPIRICAL-ExperimentalSetup, SHOWN]
- The proposed algorithm achieves higher feature‑selection stability than truncated gradient across permutations. [C-EMPIRICAL-FeatureSelectionStability, SHOWN]

## Requirements: assumptions you must respect

Explicit ones are stated by the paper; implicit ones are what the code or experiments rely on without saying so.

- The amount of information available in each feature can be quantified to adapt the shrinkage. [A-DESIGN-InfoQuant, explicit]
- The regularization term is L1, defined as Ψ(w) = g||w||1, where g is a regularizing parameter. Without it: If the algorithm relies on L2 or other norms, the sparsity induction mechanism described may not hold. [A-DESIGN-L1Reg, explicit]
- The K SGD updates in a burst are equally informative for determining the truncation threshold. [A-DESIGN-EqualInfo, implicit]
- The target rejection rate β_s is defined to lie in the interval [0,1] for every stage s. [A-DESIGN-TargetRejectionRate, explicit]
- The annealing rate γ is selected to balance exploration and exploitation, with negative γ preferred for highly sparse data and positive γ for dense data. [A-ANNEALING-Rate-Choice, explicit]
- The purging threshold π0 is sufficiently large such that π0 ∈ 2^{1}+2p(q g−d*) , 1. Without it: [] [A-DESIGN-HighPurgingThreshold, explicit]
- The input features have on average d nonzero entries per example Without it: [] [A-DESIGN-AvgNonzero, explicit]
- The tuning parameter α is positive and adjusts the annealing rate of the truncation frequency. [A-DESIGN-AlphaPositive, explicit]
- The stability of the algorithm is measured by the empirical average of the Kendall tau distance between weight vectors obtained from B=50 random permutations of the training data. Without it: If a different stability metric or number of permutations is used, the stability comparisons are invalid. [A-EMPIRICAL-StabilityMetric, explicit]
- The amount of shrinkage applied to a feature should be approximately proportional to its data density. [A-DESIGN-LinearShrinkageRelation, implicit]
- π0 is chosen sufficiently large such that π0 ∈ 2 + 2p(qg −d∗ ), ensuring C ≥ 0 in inequality (22). Without it: [] [A-DESIGN-Assumption1, explicit]
- The gravity parameter q_t is greater than the sparsity level d* for all t = 1, ..., T. Without it: If q_t <= d*, the term 2π0 C (1 - sqrt(q_t^2 / (2π0 p) - d*)) in Lemma 1 becomes negative, invalidating the non-increase bound in Equation (35). [A-DESIGN-Assumption3, explicit]

## Where it fails

- If the datasets are not representative of the target application domain. [C-EMPIRICAL-ExperimentalSetup]
- If the baseline implementations do not follow the described update rules or parameter settings. [C-DESIGN-BaselineAlgorithms]
- L(w, z) is not convex [C-THEOREM-2-RegretBound]
- Assumption 1 (gradient bound) is violated [C-THEOREM-2-RegretBound]
- Assumption 3 (q_t > d*) is violated [C-THEOREM-2-RegretBound]
- The estimation of stable features is not consistent [C-DESIGN-StabilityPenalty]

## Not established: do not rely on these

The paper says these, but a check failed, a challenge stands, or there is no support.

- We introduce a stabilized truncated stochastic gradient descent algorithm with adaptive soft‑thresholding and stability selection. [C-DESIGN-StabilizedTruncSGD, ASSERTED]
- Numerical experiments show that the proposed algorithm compares favorably with the original truncated gradient SGD in prediction accuracy, achieving better sparsity and stability. [C-EMPIRICAL-NumExpFavorable, ASSERTED]
- Stochastic gradient descent enjoys exceptionally low computational complexity while attaining steady convergence under mild conditions. [C-INTERP-SGD-Complexity, ASSERTED]
- The computational complexity per iteration of the stabilized truncated SGD algorithm remains linear in the number of nonzero features, matching that of standard truncated gradient methods. [C-DESIGN-ComputationalComplexity, ASSERTED]
- A novel hyperparameter, rejection rate, is introduced and gradually annealed to balance exploration of sparse feature combinations and exploitation of selected features. [C-DESIGN-RejectionRate, ASSERTED]
- Sparsity is induced by subjecting the SGD weight vector to a soft-threshold operator T with a gravity parameter g every K iterations. [C-DESIGN-SoftThresholding, ASSERTED]
- The algorithm’s informative truncation with adaptive gravity and stability selection reduces feature selection variance and improves robustness to sparsity. [C-DESIGN-InformativeTruncation, ASSERTED]
- Using an annealed reject rate reduces the frequency of truncation, improving sparsity and stability on sparse inputs. [C-DESIGN-AnnealedRejectRate, ASSERTED]
- Informative truncation reduces truncation bias caused by feature sparsity heterogeneity. [C-DESIGN-InformativeTruncationBiasReduction, ASSERTED]
- Informative truncation reduces variability in the resulting sparse weight vector during training. [C-DESIGN-InformativeTruncationVariabilityReduction, ASSERTED]
- Informative truncation is computationally efficient and avoids data pre‑processing for locating sparse entries. [C-DESIGN-InformativeTruncationEfficiency, ASSERTED]
- Initializing the algorithm with a high rejection rate encourages early sparsity, allowing rapid reduction of irrelevant features and faster convergence. [C-DESIGN-InitHighRejectionRate, ASSERTED]
- Stabilization yields a positive lower bound on the expected difference between distances of non‑stabilized and stabilized weight vectors to w*. [C-DESIGN-StabilizationGain, ASSERTED]
- Informative truncation provides a non‑negative expected improvement in squared error over uniform gravity under Assumption 3. [C-DESIGN-InformativeTruncationGain, ASSERTED]
- Under Assumptions 1‑3 and a sufficiently large purging threshold, the expected regret of Algorithm 4 is bounded above as stated in Theorem 1. [C-DESIGN-RegretBound, ASSERTED]
- Using accumulated counters κs and bs across stages improves selection probability estimation for scarce features, leading to more accurate sparse learning and steadier convergence. [C-DESIGN-AccumulatedCounterImprovement, ASSERTED]
- Increasing the burst size K_s in later stages reduces erroneous truncation and facilitates faster convergence of the algorithm. [C-DESIGN-AdaptiveBurstFasterConvergence, ASSERTED]
- The proposed algorithm achieves favorable prediction accuracy and feature selection compared to the original truncated gradient algorithm. [C-DESIGN-ImprovedPerformance, ASSERTED]
- Shrinkage magnitude should be proportional to feature data density. [C-DESIGN-LinearShrinkageRelation, ASSERTED]
- The proposed algorithm does not exhibit a pre‑exposed preference towards any density level in feature selection. [C-DESIGN-FeatureSelectionStability, ASSERTED]
