# Consulting Ledger: AI for Rigor and Reproducibility

This repository compares two independent AI-assisted claim-ledger reproductions of the same paper:

> Ma, Y. and Zheng, T. (2016). *Stabilized Sparse Online Learning for Sparse Data.* arXiv:1604.06498.

## Contributors

| Contributor | AI workflow | Start here (TL;DR) |
|---|---|---|
| Mia | Ledger Lab and Claude Code, with documented coding-agent assistance | [mia/README.md](mia/README.md) |
| Audrey | Ledger Lab and ChatGPT, with documented coding-agent assistance | [audrey/transfer-kit/START-HERE.md](audrey/transfer-kit/START-HERE.md) |

## Comparison

| Version | Where |
|---|---|
| Human-written | [reflection_comparison/reflection_and_comparison.md](reflection_comparison/reflection_and_comparison.md) |
| AI-generated | [reflection_comparison/AI_generated_comparison/](reflection_comparison/AI_generated_comparison/) ([ledger](reflection_comparison/AI_generated_comparison/ledger-comparison.md), [feedback](reflection_comparison/AI_generated_comparison/feedback-comparison.md)) |

## Repository layout

```text
.
├── mia/                    Mia's transfer kit, reproduction code, and results
├── audrey/                 Audrey's transfer kit and five-claims check
└── reflection_comparison/  Human-written and AI-generated comparisons
```