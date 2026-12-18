# Consulting Ledger: AI for Rigor and Reproducibility

This repository compares two independent AI-assisted claim-ledger reproductions of the same paper:

> Ma, Y. and Zheng, T. (2016). *Stabilized Sparse Online Learning for Sparse Data.* arXiv:1604.06498.

## Contributors

| Contributor | AI workflow | Start here (TL;DR) |
|---|---|---|
| Mia | Ledger Lab and Claude Code, with documented coding-agent assistance | [mia/README.md](mia/README.md) |
| Audrey | Ledger Lab and ChatGPT, with documented coding-agent assistance | [audrey/README.md](audrey/transfer-kit/START-HERE.md) |

## Comparison

The file [report](reflection_comparison/reflection_and_comparison.md) contains our actual report, including our thoughts on the process and the output.

The files ([ledger](reflection_comparison/AI_generated_comparison/ledger-comparison.md) and [feedback](reflection_comparison/AI_generated_comparison/feedback-comparison.md)) contain the AI output analyzing our independently produced ledgers then the output for analyzing our independently produced ledger feedback files.


## Repository layout

```text
.
├── mia/                    Mia's transfer kit, reproduction code, and results
├── audrey/                 Audrey's transfer kit and five-claims check
└── reflection_comparison/  Human-written and AI-generated comparisons
```