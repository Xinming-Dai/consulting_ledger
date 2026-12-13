# Project framing, paper, and data

## Project option and suitability

This project uses Option II: **Build a claim ledger for a new paper**.

The paper is Ma and Zheng (2016), *Stabilized Sparse Online Learning for Sparse Data*. It describes a method for sparse online classification.

The paper is suitable for this project for four reasons:

- It is public.
- The authors released R code and a Dexter data file.
- The release includes an example script.
- The paper makes method, theory, and experiment claims that the project can check separately.

The paper includes substantial theory. The code is research code, not a maintained software package. These facts help this project test whether an AI-generated ledger connects paper claims, code, and results correctly.

The assignment suggested this paper. Audrey also studies this paper with a different AI workflow. This repository does not report a comparison until it adds evidence for that comparison.

## Method under study

Stabilized truncated SGD is a sparse online learning method. It adds stability selection and adaptive rejection or gravity to truncated SGD.

The paper describes informative truncation. This rule shrinks each feature in proportion to evidence for that feature.

The main experiment checks the paper's qualitative ordering. Stabilized truncated SGD should produce a sparse model and compare well with standard SGD and truncated gradient.

## Sources and identities

| Resource | Identity used here |
|---|---|
| Paper | [arXiv:1604.06498](https://arxiv.org/abs/1604.06498) |
| Released code | `TZstats-Columbia/StablizedTruncatedSGD-YTM`, commit `c80b634` |
| Dataset | `mia/my-reproduction/authors-code/data/dat_dexter_scale.RData` from the bundled release |
| Ledger source metadata | `source.json` |

The reproduction report identifies 7,751 features in the supplied Dexter file. The paper's table lists 20,000 Dexter features. Therefore, this project does not claim a like-for-like numerical reproduction.
