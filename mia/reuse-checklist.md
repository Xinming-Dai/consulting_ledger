# Before you reuse: Stabilized Sparse Online Learning for Sparse Data

Built from the verified claim ledger. Every line ends with the ledger id it comes from, so you can look up the quote, the code line or the check behind it.

## 1. Check that these assumptions hold for you

- [ ] Feature sparsity is heterogeneous across dimensions in high‑dimensional sparse data. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-IMPLICIT-HETEROGENEOUS_SPARSITY`
- [ ] The regularization term Ψ(w) is specifically the L1 norm scaled by a parameter g, i.e., Ψ(w) = g||w||1. *(explicit in the paper; check your setup or pipeline for it)* `A-IMPLICIT-L1_REGULARIZATION`
- [ ] The K SGD updates in a burst are equally informative. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-IMPLICIT-EQUIVALENT_INFORMATION`
- [ ] The counter vector \tilde{k} correctly counts the number of informative updates for each feature within a burst. *(implicit in the paper; check your setup or pipeline for it)* `A-IMPLICIT-COUNTER_ACCURACY`
- [ ] The data satisfy mild regularity conditions that allow a lower bound on expected convergence improvement when stability selection is employed. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-MILD-ASSUMPTIONS`
- [ ] Adaptive gravity scheme can be tuned to achieve a target rejection rate β via equation (11). *(implicit in the paper; check your setup or pipeline for it)* `A-IMPLICIT-ADAPTIVE_GRAVITY`
- [ ] The input features have a bounded average number of nonzero entries per sample *(implicit in the paper; check it on your own data)* `A-IMPLICIT-AVERAGE_NONZERO_ENTRIES`
- [ ] The burst size K can be adaptively increased over stages without invalidating the convergence guarantees of Theorem 1. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-IMPLICIT-ADAPTIVE_BURST_SIZE`
- [ ] The amount of shrinkage applied to a feature should be approximately proportional to its data density. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-IMPLICIT-SHRINKAGE_PROPORTIONALITY`
- [ ] The training data are presented in a single fixed ordering during learning. *(implicit in the paper; check your setup or pipeline for it)* `A-IMPLICIT-TRAINING_DATA_ORDERING`
- [ ] The model is a linear prediction model where the gradient is δt = G(f_{w_{t-1}}(x_t))x_t. *(explicit in the paper; check your setup or pipeline for it)* `A-IMPLICIT-LINEAR_MODEL`
- [ ] For all t, the squared norm of the gradient satisfies \|∇w_{t-1} L(w_{t-1},z)\|^2 \le A L(w_{t-1},z) + B. *(implicit in the paper; no test exists; argue it from what you know about your domain)* `A-IMPLICIT-GRADIENT_NORM_BOUND`

## 2. Go / no-go gate

- [ ] verify that the informative truncation bound holds: E||w̄₁−w*||² ≤ E||ŵ₁−w*||² [C-THM-LEMMA2_INFORMATIVE_TRUNCATION, PROVEN]
- [ ] check that the adaptive gravity parameters satisfy the supremum condition (eq. 11) [C-DESIGN-ADAPTIVE_GRAVITY, ASSERTED]
- [ ] ensure the burst‑size formula yields K_s ≥ K₀ and respects the logarithmic growth [C-DESIGN-ADAPTIVE_BURST_SIZE, PROVEN]
- [ ] confirm the stability‑selection step improves Cohen’s κ above baseline [C-DESIGN-COHENS_KAPPA_STABILITY, SHOWN]
- [ ] run a small pilot to see regret follows O(T) as per Corollary 1 [C-THEOREM-COROLLARY1, PROVEN]

## 3. What you must have

- [ ] initial weight vector and learning rate schedule (η=√1/T) [C-THEOREM-COROLLARY1]
- [ ] feature‑wise update counters that correctly track informative updates [A-IMPLICIT-COUNTER_ACCURACY, C-THM-LEMMA2_INFORMATIVE_TRUNCATION]
- [ ] adaptive gravity parameters (g0, β, γ) satisfying the supremum condition in eq. (11) [A-IMPLICIT-ADAPTIVE_GRAVITY, C-DESIGN-ADAPTIVE_GRAVITY]
- [ ] burst size K_s computed per stage via K_s = K_0 log(1/α)^{d_{s‑1}} [C-DESIGN-ADAPTIVE_BURST_SIZE]
- [ ] data presented in a fixed order with bounded average non‑zero entries per sample [A-IMPLICIT-AVERAGE_NONZERO_ENTRIES, A-IMPLICIT-TRAINING_DATA_ORDERING]

## 4. What you can rely on

Established by a proof, the paper's own experiment, a passing check, or the code itself.

- **PROVEN** Informative truncation reduces truncation bias by applying feature‑specific gravity proportional to the number of informative updates. `C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS`
- **PROVEN** Stability selection yields a lower bound on expected convergence improvement in truncated SGD. `C-THEOREM-LOWER_BOUND_IMPROVEMENT`
- **PROVEN** Stabilization yields a positive lower bound on the expected difference between the squared distances of non‑stabilized and stabilized weight vectors to a highly sparse target w* when the purging threshold π0 is sufficiently high. `C-THM-LEMMA1_STABILIZATION_GAIN`
- **PROVEN** With informative truncation, the expected squared error after the first burst is no larger than with uniform gravity, i.e., E||w̄1−w*||^2−||ŵ1−w*||^2 ≥ 0 under Assumption 3. `C-THM-LEMMA2_INFORMATIVE_TRUNCATION`
- **PROVEN** Under Assumptions 1‑3 and a sufficiently large purging threshold π0, the expected regret of Algorithm 4 is bounded above by the expression given in Theorem 1. `C-THM-REGRET_BOUND_ALG4`
- **PROVEN** With a learning rate η=√1/T, the expected regret of Algorithm 4 is bounded by O(T) `C-THEOREM-COROLLARY1`
- **PROVEN** The algorithm updates the burst size K_s at the end of each stage using the formula K_s = K_0 log(1/alpha)^{d_{s-1}} to reduce erroneous truncation and facilitate convergence. `C-DESIGN-ADAPTIVE_BURST_SIZE`
- **PROVEN** Feature selection stability is measured by the expected Cohen's kappa coefficient between selected feature subsets from two random permutations of the data. `C-DESIGN-COHENS_KAPPA_STABILITY`
- **PROVEN** Lemma 2 is proved: The stabilized truncated weight vector ŵ1 has a squared error to w* less than or equal to the non-stabilized truncated weight vector w̄1. `C-THEOREM-LEMMA2_PROOF`
- **PROVEN** Informative truncation (using counter k̃1) reduces the squared error compared to uniform truncation (using K) in the first burst. `C-THEOREM-LEMMA2_INFORMATIVE_TRUNCATION`
- **PROVEN** Under the gradient norm bound and the gravity schedule, the expected loss satisfies \( \frac{1}{T}\sum_{t=1}^T E[L(w_t, z_t)] \le L(w, z) + \frac{K g_{0}}{\eta A} \|w\|_1 + \frac{B}{A} + \frac{\|w^* - w_1\|^2}{2\eta T} - \frac{1}{2\eta T}\sum_{t=1}^T \epsilon_t^2 (|\hat S_{\epsilon,t}| - |\Omega_t|) \). `C-THEOREM-EXPECTED_LOSS_BOUND`
- **PROVEN** Summing inequality (36) over t=1..T yields the telescoping bound (37) on cumulative expected loss and regularization terms. `C-EMPIRICAL-BOUND_TELESCOPING_SUM`
- **SHOWN** Stabilized truncated SGD achieves higher sparsity and stability than standard truncated SGD on high-dimensional sparse data. `C-EMPIRICAL-STABILITY_SPARSE`
- **SHOWN** Stability selection reduces the estimation variance of the weight vector in sparse learning. `C-EMPIRICAL-REDUCED_VARIANCE`
- **SHOWN** Annealed rejection rate improves feature purging efficiency during adaptive gravity. `C-EMPIRICAL-REJECTION_RATE_ANNEALING`
- …and 6 more in the ledger.

## 5. Treat with care

Stated without support, contested, or weakened by a challenge.

- **ASSERTED** We introduce a stabilized truncated stochastic gradient descent algorithm that employs adaptive soft‑thresholding and stability selection. `C-DESIGN-STA_TRUNC_SGD`
- **ASSERTED** Numerical experiments show that the proposed algorithm compares favorably with the original truncated gradient SGD in prediction accuracy, achieving better sparsity and stability. `C-EMPIRICAL-ADVANTAGE`
- **ASSERTED** Stochastic gradient descent enjoys low computational complexity while attaining steady convergence under mild conditions. `C-THEOREM-SGD_CONVERGENCE`
- **ASSERTED** Algorithm 4, Stabilized Truncated Stochastic Gradient Descent, is a design that incorporates adaptive gravity with an annealed rejection rate to achieve sparse online learning. `C-DESIGN-STABILIZED_TRUNC_SGD`
- **ASSERTED** The algorithm introduces a 'rejection rate' hyperparameter that is gradually annealed to balance exploration of sparse feature combinations and exploitation of selected features. `C-DESIGN-REJECTION_RATE_ANNEALING`
- **ASSERTED** Standard SGD with L1 regularization is inefficient for maintaining sparse weight vectors due to the computational cost of L1-ball projection and random fluctuations causing weights to deviate from zero. `C-DESIGN-TRUNCATED_SGD_BASELINE`
- **ASSERTED** The algorithm uses informative truncation that only discards features after sufficient evidence, improving sparsity. `C-DESIGN-INFORMATIVE_TRUNCATION`
- **ASSERTED** The adaptive gravity scheme adjusts the base gravity g0 at each stage to meet a target rejection rate β using the supremum condition in equation (11). `C-DESIGN-ADAPTIVE_GRAVITY`
- **ASSERTED** The rejection‑rate annealing function φ defined in equation (12) monotonically decreases β as sparsity ds declines, with larger γ accelerating the decay. *(open: No proof or empirical evidence is provided in the paper, code, or checks to support the monotonicity claim.)* `C-DESIGN-REJECTION_RATE_ANNEALING_FUNCTION`
- **ASSERTED** The stabilized truncated SGD algorithm satisfies an online regret bound under Assumptions 1–3, with the effect of adaptive gravity and annealed rejection rate omitted for simplicity. `C-THEOREM-REGRET_BOUND_STABILIZED_SGD`
- **ASSERTED** The paper proposes tuning the annealing rate γ and maximum rejection rate β0 to balance exploration and exploitation in the adaptive gravity scheme. `C-DESIGN-ADAPTIVE_GRAVITY_TUNING`
- **ASSERTED** Algorithm 4 runs in O(d log d) time per iteration, where d is the average number of nonzero features `C-DESIGN-COMPUTATIONAL_COMPLEXITY`
- **ASSERTED** Using accumulated counters κs and truncation indicators bs across stages improves selection probability for scarce features *(open: No proof, experiment, or code verification demonstrates the claimed improvement.)* `C-DESIGN-ACCUMULATED_COUNTER_IMPROVEMENT`
- **ASSERTED** All datasets are normalized so that each feature has variance 1 before training. *(open: The paper only states the normalization; no evidence is provided to verify it.)* `C-DESIGN-DATA_NORMALIZATION`
- **SHOWN** Figure 3 illustrates the distribution of feature sparsity levels in the Dorothea dataset, with point size scaling to the proportion of features in each level, showing that the proposed algorithm does not exhibit a pre-exposed preference towards any density level. *(claim narrowed: The figure caption states that point size scales with the proportion of features in each sparsity level, but the text and figure do not expl)* `C-EMPIRICAL-UNIFORM_SPARSITY_DISTRIBUTION`
- **ASSERTED** The gravity parameter g_t is set to g_{0,t} = η g_{0,t} if t/K is integer, otherwise 0; similarly for g_t used in truncation. `C-DESIGN-GRAVITY_SCHEDULE`

## 8. After you run it

- [ ] measure feature‑selection stability via Cohen’s κ and compare to baseline [C-EMPIRICAL-STABILITY_MEASURE, SHOWN]
- [ ] track regret over iterations and verify O(T) scaling [C-THEOREM-COROLLARY1, PROVEN]
- [ ] monitor the distribution of per‑feature gravity to ensure informative truncation bias reduction [C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS, PROVEN]
- [ ] record sparsity level per stage to confirm adaptive burst size reduces erroneous truncation [C-DESIGN-ADAPTIVE_BURST_SIZE, PROVEN]
- [ ] evaluate variance of weight estimates to confirm stability selection effect [C-EMPIRICAL-REDUCED_VARIANCE, SHOWN]
