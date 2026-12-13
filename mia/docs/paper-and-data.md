# Project framing, paper, and data

## Project option and suitability

This is Option II: **Build a claim ledger for a new paper.** The selected paper is Ma and Zheng (2016), *Stabilized Sparse Online Learning for Sparse Data*. It is a methods paper on sparse online classification. It is suitable for a rigor-and-reproducibility project because it provides a public paper, released R code, a bundled Dexter dataset, a concrete example script, mathematical method claims, and empirical claims that can be tested separately.

The paper is not a trivial example: it contains substantial theory and the released code is research code rather than a polished package. That is a productive feature for this assignment because it allows the project to test whether an AI-generated ledger accurately connects paper claims, executable code, and observed results.

The paper was suggested in the assignment context. A teammate is independently exploring the same paper with a different AI workflow, which may support a later comparison; no such comparison is claimed in this repository unless added with evidence.

## Method under study

Stabilized truncated SGD is a sparse online learning method. It extends truncated SGD with stability selection, adaptive rejection/gravity, and a paper-level “informative truncation” idea that aims to shrink a feature in proportion to the amount of evidence accumulated for it.

The primary empirical question here is whether the released Dexter example preserves the paper's qualitative ordering: stabilized truncated SGD should be sparse and should perform competitively against standard SGD and truncated gradient.

## Sources and identities

| Resource | Identity used here |
|---|---|
| Paper | [arXiv:1604.06498](https://arxiv.org/abs/1604.06498) |
| Released code | `TZstats-Columbia/StablizedTruncatedSGD-YTM`, commit `c80b634` |
| Dataset | `mia/my-reproduction/authors-code/data/dat_dexter_scale.RData` from the bundled release |
| Ledger source metadata | `source.json` |

The supplied Dexter file has 7,751 features according to the reproduction report. This differs from the 20,000-feature Dexter entry reported in the paper's table, so this project does not claim a like-for-like numerical reproduction.
