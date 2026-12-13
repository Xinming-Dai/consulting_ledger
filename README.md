# Consulting Ledger: AI for Rigor and Reproducibility

This repository compares two independent AI-assisted claim-ledger reproductions of the same paper:

> Ma, Y. and Zheng, T. (2016). *Stabilized Sparse Online Learning for Sparse Data.* arXiv:1604.06498.

Each contributor keeps their ledger, prompts/task descriptions, reproduction code, raw outputs, and reflection in a separate folder. This preserves the evidence needed to compare AI workflows without overwriting or blending results.

## Contributors

| Contributor | AI workflow | Materials |
|---|---|---|
| Mia | Ledger Lab and Claude Code, with documented coding-agent assistance | [mia/](mia/README.md) |
| Audrey | ChatGPT workflow | [audrey/](audrey/README.md) |

## Comparison

The shared comparison belongs in [comparison/comparison.md](comparison/comparison.md). It should compare only completed, cited work and explicitly distinguish workflow differences from result differences.

## Repository rules

- Do not edit another contributor's folder without agreement.
- Preserve raw AI outputs, result files, and logs; add reviewed corrections separately.
- Keep prompts or task descriptions, environment details, code versions, data provenance, seeds, and patches with each reproduction.
- Use pull requests to merge work into `main`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the branch and collaboration workflow. The assignment requirements are preserved in [CLAUDE.md](CLAUDE.md).

## Cloning

The authors' released code is pinned as a Git submodule. Clone with:

```sh
git clone --recurse-submodules git@github.com:Xinming-Dai/consulting_ledger.git
```

If you already cloned the repository, run `git submodule update --init --recursive` before rerunning Mia's experiment.
