# Reflection: AI, claim ledgers, and reproducibility

## What worked

This project used the Claim Ledger framework to study *Stabilized Sparse Online Learning for Sparse Data* by Ma and Zheng (2016). I selected it because it was suggested in the assignment context, provides public code and a Dexter example, and offers an opportunity to compare independently produced AI-assisted workflows: I used a coding-agent workflow, while my teammate Audrey is using ChatGPT. That comparison is a motivation for the project, not a finding reported here.

Ledger Lab produced the initial ledger from the paper and the authors' released code at commit `c80b634`. The resulting artifacts did a useful job of compressing a long paper into claims, assumptions, sources, and statuses. In particular, the ledger led directly to a small test of informative truncation and to the paper's Dexter experiment. It also made it easier to distinguish a paper claim from an assumption or an empirical result.

The 50-seed Dexter run recovered an important qualitative result. Stabilized truncated SGD had the lowest mean reported test error (12.00%) and was dramatically sparser (1.00% nonzero weights) than standard SGD (19.92%, 48.59%) and truncated gradient (18.19%, 54.19%). This gives evidence that the released code can reproduce the paper's central directional claim: stabilization can yield a sparse model with competitive or better predictive performance.

## What did not work

The exact numerical results did not reproduce. The paper reports a 6.58% test error and 1.98% nonzero weights for stabilized truncated SGD; this run obtained 12.00% and 1.00%. The supplied Dexter data has 7,751 features, while the paper describes a 20,000-feature version in its experimental table. The available code and its example settings also differ from the paper. These differences mean the result is a qualitative replication, not a direct confirmation of the published numbers.

The strongest failure concerned informative truncation. The ledger correctly suggested that the paper applies a feature-specific amount of shrinkage based on the number of informative updates. However, it did not state the soft-threshold formula, did not adequately specify how counters enter the threshold, and did not record that the released code does something different. The hinge implementation thresholds all weights using a quantile of their absolute values; the logistic truncated-gradient operator applies one gravity value to every feature. Neither can express the paper-level rule with a separate gravity for each feature.

The review also found an incorrect adaptive-burst-size formula in the ledger, despite its `PROVEN` status, and a garbled gravity-schedule claim. Those are serious failures because a reader could implement the wrong method while believing the ledger was verified. The original code additionally required a one-line patch before the hinge experiment could run, and its reported stabilized score takes the best test error across bursts and chains. Because that chooses using the test set, it is optimistic; the final-burst estimate is 14.76% instead of 12.00%.

## Human oversight and framework improvements

AI accelerated extraction, organization, and test planning. It did not replace source verification. The decisive findings came from comparing the ledger with the PDF-level method description, the specific R functions, and the output CSV. A human needed to decide which discrepancy mattered, separate a code defect from a methodological difference, and avoid treating “not scored” cases as successful matches.

The Claim Ledger workflow would be stronger with four changes. First, it should require code-level facts whenever a paper has a public implementation, including file paths, line references, and a paper-versus-code consistency check. Second, mathematical formulas should be parsed or checked symbolically before a claim is marked `PROVEN`; the wrong burst-size formula should not have passed. Third, ledger statuses should distinguish “proved in the paper,” “implemented in released code,” and “empirically rerun by this project.” Finally, a generated ledger should include a reproducibility manifest: code commit, data identity and hash, environment, commands, seeds, patches, and metric-selection rule.

## Conclusion

This project supports a limited but important conclusion about AI for rigor and reproducibility. AI can make it much faster to turn a paper into a structured research plan and to surface inconsistencies. It can also create a false sense of confidence when concise claims inherit errors, omit formulas, or silently conflate a paper with its code. The ledger was valuable as a guide, but the reproduction was credible only after targeted human verification of the paper, code, and outputs.
