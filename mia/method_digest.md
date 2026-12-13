# Method digest: Stabilized Sparse Online Learning for Sparse Data

*https://arxiv.org/abs/1604.06498 · code source/code/ @ `c80b634`*

Generated from the claim ledger. Every line ends with the ledger id it comes from and that item's status. Nothing here goes beyond the ledger.

## In brief

Stabilized truncated SGD adds an adaptive soft‑threshold (gravity) and a stability‑selection step to standard truncated SGD, reducing bias from uniform truncation and improving sparsity [C-DESIGN-STA_TRUNC_SGD, C-EMPIRICAL-STABILITY_SPARSE]. It leverages informative truncation (using per‑feature counters) and adaptive burst sizes to focus updates on well‑supported features, yielding provable regret and convergence improvements [C-THM-LEMMA2_INFORMATIVE_TRUNCATION, C-DESIGN-ADAPTIVE_BURST_SIZE].

## How the method works

In the order the method runs.

- Informative truncation reduces truncation bias by applying feature‑specific gravity proportional to the number of informative updates. [C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS, PROVEN]
- The algorithm updates the burst size K_s at the end of each stage using the formula K_s = K_0 log(1/alpha)^{d_{s-1}} to reduce erroneous truncation and facilitate convergence. (Requires tuning parameter alpha > 0 and initial burst size K_0 > 0.) [C-DESIGN-ADAPTIVE_BURST_SIZE, PROVEN]
- Feature selection stability is measured by the expected Cohen's kappa coefficient between selected feature subsets from two random permutations of the data. (Empirically approximated by the average over B random permutations.) [C-DESIGN-COHENS_KAPPA_STABILITY, PROVEN]

## Theory

- Stability selection yields a lower bound on expected convergence improvement in truncated SGD. (none) [C-THEOREM-LOWER_BOUND_IMPROVEMENT, PROVEN]
- Stabilization yields a positive lower bound on the expected difference between the squared distances of non‑stabilized and stabilized weight vectors to a highly sparse target w* when the purging threshold π0 is sufficiently high. [C-THM-LEMMA1_STABILIZATION_GAIN, PROVEN]
- With informative truncation, the expected squared error after the first burst is no larger than with uniform gravity, i.e., E||w̄1−w*||^2−||ŵ1−w*||^2 ≥ 0 under Assumption 3. [C-THM-LEMMA2_INFORMATIVE_TRUNCATION, PROVEN]
- Under Assumptions 1‑3 and a sufficiently large purging threshold π0, the expected regret of Algorithm 4 is bounded above by the expression given in Theorem 1. [C-THM-REGRET_BOUND_ALG4, PROVEN]
- With a learning rate η=√1/T, the expected regret of Algorithm 4 is bounded by O(T) [C-THEOREM-COROLLARY1, PROVEN]
- Lemma 2 is proved: The stabilized truncated weight vector ŵ1 has a squared error to w* less than or equal to the non-stabilized truncated weight vector w̄1. (Proof relies on the condition λj = 0 if wj* = 0 and unbiasedness of stochastic gradients.) [C-THEOREM-LEMMA2_PROOF, PROVEN]
- Informative truncation (using counter k̃1) reduces the squared error compared to uniform truncation (using K) in the first burst. (Assumes k̃1,j ≤ K for all j.) [C-THEOREM-LEMMA2_INFORMATIVE_TRUNCATION, PROVEN]
- Under the gradient norm bound and the gravity schedule, the expected loss satisfies \( \frac{1}{T}\sum_{t=1}^T E[L(w_t, z_t)] \le L(w, z) + \frac{K g_{0}}{\eta A} \|w\|_1 + \frac{B}{A} + \frac{\|w^* - w_1\|^2}{2\eta T} - \frac{1}{2\eta T}\sum_{t=1}^T \epsilon_t^2 (|\hat S_{\epsilon,t}| - |\Omega_t|) \). [C-THEOREM-EXPECTED_LOSS_BOUND, PROVEN]

## Results the method should reproduce

- Stabilized truncated SGD achieves higher sparsity and stability than standard truncated SGD on high-dimensional sparse data. [C-EMPIRICAL-STABILITY_SPARSE, SHOWN]
- Stability selection reduces the estimation variance of the weight vector in sparse learning. (none) [C-EMPIRICAL-REDUCED_VARIANCE, SHOWN]
- Annealed rejection rate improves feature purging efficiency during adaptive gravity. (none) [C-EMPIRICAL-REJECTION_RATE_ANNEALING, SHOWN]
- Initializing the algorithm with a high rejection rate quickly reduces the weight vector to a sparse state and improves early‑stage exploration. [C-EMPIRICAL-INIT_HIGH_REJECTION, SHOWN]
- The experimental evaluation uses the Dorothea dataset with feature selection fraction plotted against sparsity level. [C-EMPIRICAL-SETUP, SHOWN]
- Feature selection stability is quantified using Cohen’s kappa coefficient as defined in equation (17). [C-EMPIRICAL-STABILITY_MEASURE, SHOWN]
- The experiments evaluate the algorithm on five real‑world classification datasets (RCV1, Dexter, Dorothea, Gisette, Arcene) with up to 100 000 features, using 70‑30 random splits, normalizing each feature to variance 1, and measuring performance over 5–60 passes. [C-EMPIRICAL-EXPERIMENT_SETUP, SHOWN]
- Empirical results justify the informative truncation introduced in Section 3.1, as the proposed algorithm yields a uniform distribution of selected feature sparsity levels unlike the truncated gradient algorithm. [C-EMPIRICAL-INFORMATIVE_TRUNCATION_JUSTIFICATION, SHOWN]
- Figure 3 illustrates the distribution of feature sparsity levels in the Dorothea dataset, with point size scaling to the proportion of features in each level, showing that the proposed algorithm does not exhibit a pre-exposed preference towards any density level. (The figure visualizes the distribution but does not provide a statistical test for uniformity.) [C-EMPIRICAL-UNIFORM_SPARSITY_DISTRIBUTION, SHOWN]
- The proposed algorithm demonstrates superior feature‑selection stability compared to the original truncated gradient algorithm, showing greater overlap of selected features across data permutations. [C-EMPIRICAL-STABILITY_SUPERIORITY, SHOWN]
- Summing inequality (36) over t=1..T yields the telescoping bound (37) on cumulative expected loss and regularization terms. [C-EMPIRICAL-BOUND_TELESCOPING_SUM, PROVEN]

## Requirements: assumptions you must respect

Explicit ones are stated by the paper; implicit ones are what the code or experiments rely on without saying so.

- Feature sparsity is heterogeneous across dimensions in high‑dimensional sparse data. [A-IMPLICIT-HETEROGENEOUS_SPARSITY, implicit]
- The regularization term Ψ(w) is specifically the L1 norm scaled by a parameter g, i.e., Ψ(w) = g||w||1. Without it: If a different regularization (e.g., L2 or Elastic Net) is used, the sparsity induction mechanism changes. [A-IMPLICIT-L1_REGULARIZATION, explicit]
- The K SGD updates in a burst are equally informative. [A-IMPLICIT-EQUIVALENT_INFORMATION, implicit]
- The counter vector \tilde{k} correctly counts the number of informative updates for each feature within a burst. [A-IMPLICIT-COUNTER_ACCURACY, implicit]
- The data satisfy mild regularity conditions that allow a lower bound on expected convergence improvement when stability selection is employed. Without it: [] [A-MILD-ASSUMPTIONS, implicit]
- Adaptive gravity scheme can be tuned to achieve a target rejection rate β via equation (11). Without it: [] [A-IMPLICIT-ADAPTIVE_GRAVITY, implicit]
- The input features have a bounded average number of nonzero entries per sample Without it: [] [A-IMPLICIT-AVERAGE_NONZERO_ENTRIES, implicit]
- The burst size K can be adaptively increased over stages without invalidating the convergence guarantees of Theorem 1. Without it: If the regret bound derivation relies on K being constant for the martingale difference sequence properties. [A-IMPLICIT-ADAPTIVE_BURST_SIZE, implicit]
- The amount of shrinkage applied to a feature should be approximately proportional to its data density. Without it: [] [A-IMPLICIT-SHRINKAGE_PROPORTIONALITY, implicit]
- The training data are presented in a single fixed ordering during learning. [A-IMPLICIT-TRAINING_DATA_ORDERING, implicit]
- The model is a linear prediction model where the gradient is δt = G(f_{w_{t-1}}(x_t))x_t. Without it: If the model is non-linear, the gradient structure δt,j = δt,j 1(|xt,j| > 0) may not hold. [A-IMPLICIT-LINEAR_MODEL, explicit]
- For all t, the squared norm of the gradient satisfies \|∇w_{t-1} L(w_{t-1},z)\|^2 \le A L(w_{t-1},z) + B. [A-IMPLICIT-GRADIENT_NORM_BOUND, implicit]

## Where it fails

- If the stable set does not shrink sufficiently, leading to persistent high truncation rates. [C-DESIGN-ADAPTIVE_BURST_SIZE]
- If the number of permutations B is too small to estimate the expectation reliably. [C-DESIGN-COHENS_KAPPA_STABILITY]
- If the model is not linear [C-THEOREM-LEMMA2_PROOF]
- If the stochastic gradients are biased [C-THEOREM-LEMMA2_PROOF]
- If the counter k̃1 is inaccurate or exceeds K [C-THEOREM-LEMMA2_INFORMATIVE_TRUNCATION]

## Not established: do not rely on these

The paper says these, but a check failed, a challenge stands, or there is no support.

- We introduce a stabilized truncated stochastic gradient descent algorithm that employs adaptive soft‑thresholding and stability selection. [C-DESIGN-STA_TRUNC_SGD, ASSERTED]
- Numerical experiments show that the proposed algorithm compares favorably with the original truncated gradient SGD in prediction accuracy, achieving better sparsity and stability. [C-EMPIRICAL-ADVANTAGE, ASSERTED]
- Stochastic gradient descent enjoys low computational complexity while attaining steady convergence under mild conditions. [C-THEOREM-SGD_CONVERGENCE, ASSERTED]
- Algorithm 4, Stabilized Truncated Stochastic Gradient Descent, is a design that incorporates adaptive gravity with an annealed rejection rate to achieve sparse online learning. [C-DESIGN-STABILIZED_TRUNC_SGD, ASSERTED]
- The algorithm introduces a 'rejection rate' hyperparameter that is gradually annealed to balance exploration of sparse feature combinations and exploitation of selected features. [C-DESIGN-REJECTION_RATE_ANNEALING, ASSERTED]
- Standard SGD with L1 regularization is inefficient for maintaining sparse weight vectors due to the computational cost of L1-ball projection and random fluctuations causing weights to deviate from zero. [C-DESIGN-TRUNCATED_SGD_BASELINE, ASSERTED]
- The algorithm uses informative truncation that only discards features after sufficient evidence, improving sparsity. [C-DESIGN-INFORMATIVE_TRUNCATION, ASSERTED]
- The adaptive gravity scheme adjusts the base gravity g0 at each stage to meet a target rejection rate β using the supremum condition in equation (11). [C-DESIGN-ADAPTIVE_GRAVITY, ASSERTED]
- The rejection‑rate annealing function φ defined in equation (12) monotonically decreases β as sparsity ds declines, with larger γ accelerating the decay. [C-DESIGN-REJECTION_RATE_ANNEALING_FUNCTION, ASSERTED]
- The stabilized truncated SGD algorithm satisfies an online regret bound under Assumptions 1–3, with the effect of adaptive gravity and annealed rejection rate omitted for simplicity. [C-THEOREM-REGRET_BOUND_STABILIZED_SGD, ASSERTED]
- The paper proposes tuning the annealing rate γ and maximum rejection rate β0 to balance exploration and exploitation in the adaptive gravity scheme. [C-DESIGN-ADAPTIVE_GRAVITY_TUNING, ASSERTED]
- Algorithm 4 runs in O(d log d) time per iteration, where d is the average number of nonzero features [C-DESIGN-COMPUTATIONAL_COMPLEXITY, ASSERTED]
- Using accumulated counters κs and truncation indicators bs across stages improves selection probability for scarce features [C-DESIGN-ACCUMULATED_COUNTER_IMPROVEMENT, ASSERTED]
- All datasets are normalized so that each feature has variance 1 before training. [C-DESIGN-DATA_NORMALIZATION, ASSERTED]
- The gravity parameter g_t is set to g_{0,t} = η g_{0,t} if t/K is integer, otherwise 0; similarly for g_t used in truncation. [C-DESIGN-GRAVITY_SCHEDULE, ASSERTED]
