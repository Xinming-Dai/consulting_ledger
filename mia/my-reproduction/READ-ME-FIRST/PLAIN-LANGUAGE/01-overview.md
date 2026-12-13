# Overview of the reproduction

This project checks two related things about the research paper *Stabilized Sparse Online Learning for Sparse Data*.

## 1. A small algorithmic check

The project first wrote a Python function called `informative_truncate` using only a supplied evidence ledger. The function removes small values from a model's weights, but removes more from features that were updated more often during a training burst.

After that function was frozen, it was compared with the authors' released R code. It matched all five scored test cases, but those cases were only the simple uniform version of the rule. Five more informative tests were not scored because the released code does not implement the same per-feature rule described in the paper.

The conclusion is that the ledger was useful but incomplete. It identified the right basic idea, but omitted the exact thresholding formula and did not warn that the released code differs from the paper.

## 2. A larger experiment on Dexter

The project also ran three methods 50 times each on the supplied Dexter dataset:

- ordinary stochastic gradient descent (SGD),
- truncated-gradient SGD, and
- stabilized truncated SGD.

The broad pattern from the paper appeared again: stabilized truncated SGD produced the sparsest model and the lowest test error among the three methods. However, its exact scores did not match the paper's reported scores. The supplied data has fewer features than the data described in the paper, and the available code uses different settings from the paper.

## Main takeaways

- The high-level result reproduced: the stabilized method performed best in this run and used far fewer features.
- The exact published numbers did not reproduce.
- The paper's description of informative truncation and the released code are meaningfully different.
- The Python function was intentionally a narrow check, not a complete reimplementation of the algorithm.
