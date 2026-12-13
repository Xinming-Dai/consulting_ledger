# Report: reproducing a result from the ledger

**Paper:** Stabilized Sparse Online Learning for Sparse Data, https://arxiv.org/abs/1604.06498
**Compared with:** https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM at commit c80b634 (R code)

## Part 1: blind function test (`informative_truncate`)

- I wrote `informative_truncate(w, counters, g0, eta)` from the ledger only. I did not open the paper or the code. I froze the function, then compared it with the authors' R code.
- **Frozen score: 5 of 5 scored cases match. 5 of 10 cases are not scored.** The matches are the uniform special case only. The 5 not-scored cases use per-feature gravity. The released code does not implement it. The released code truncates at a quantile of |v|.
- **Was the ledger enough? Partly, at most.**
  - The ledger points to the right mechanism (checked against the paper: g = g0·k̃).
  - The ledger does not contain the truncation formula. I used general knowledge.
  - The gravity-schedule text is garbled.
  - `code-map.md` has no code facts. Nothing in the ledger warns that the code differs from the paper.

## Part 2: paper-level result (Dexter, hinge loss, 50 seeds)

Details are in `../dexter-run/README.md`. The run used the authors' own example settings:

| Method | Test error % (ours / paper) | Nonzero % (ours / paper) |
|---|---|---|
| SGD | 19.92 / 7.77 | 48.59 / 29.46 |
| Truncated gradient | 18.19 / 8.37 | 54.19 / 14.74 |
| Stabilized (authors' min rule) | 12.00 / 6.58 | 1.00 / 1.98 |

The ordering of the paper's main claim reproduces. The stabilized method is the sparsest and has the lowest error. The absolute numbers do not reproduce. The data also differs from the paper's data (7,751 vs 20,000 features).

## Ledger items to fix

- `C-DESIGN-ADAPTIVE_BURST_SIZE`: the formula is wrong. The paper has `ceil(K_0 log(1/(alpha d_{s-1})))`.
- `C-DESIGN-GRAVITY_SCHEDULE`: the text is garbled.
- A new claim for the soft-threshold formula.
- Code facts for the truncation operators.
- A note that the code does not implement g0·k̃.

Details are in `ledger-feedback.md`.

## Limits

- One function and one dataset. Hinge loss only: the logistic stabilized code does not run as shipped.
- Part 1 is blind: I opened the paper only after the freeze. I may remember the paper from training.
- `reference.py` is my own mapping onto the authors' function. Not scored is not a pass.
- Part 2 used the authors' example settings, not the paper's tuned settings. It also used a different Dexter file. The numbers are not directly comparable. I patched one crash in a copy of the authors' file.
- The paper facts come from the arXiv PDF text and a subagent's reading of the HTML version. I spot-checked the key facts in the PDF: g = g0·k̃, the K_s formula, the Dexter rows of Tables 2 and 3, and the gravity schedule. I did not check other table values independently.
- This report does not cover assignment steps 1 and 2 (choosing the paper and documenting how the author built the ledger).
