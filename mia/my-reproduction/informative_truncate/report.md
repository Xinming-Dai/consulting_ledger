# Report: reproducing a result from the ledger

**Paper:** Stabilized Sparse Online Learning for Sparse Data, https://arxiv.org/abs/1604.06498
**Compared with:** https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM at commit c80b634 (R code)

## Part 1: blind function test (`informative_truncate`)
- Wrote `informative_truncate(w, counters, g0, eta)` from the ledger only (paper and code not opened), froze it, then compared with the authors' R code.
- **Frozen score: 5 of 5 scored cases match; 5 of 10 not scored.** The matches are the uniform special case only. The 5 not-scored cases use per-feature gravity, which the released code does not implement (it truncates at a quantile of |v|).
- **Was the ledger enough? Partly, at most.** It points to the right mechanism (checked against the paper: g = g0·k̃). But the truncation formula is not in it (I used general knowledge), the gravity-schedule text is garbled, and `code-map.md` has no code facts, so nothing warns that the code differs from the paper.

## Part 2: paper-level result (Dexter, hinge loss, 50 seeds)
Details in `../dexter-run/README.md`. With the authors' own example settings:

| Method | Test error % (ours / paper) | Nonzero % (ours / paper) |
|---|---|---|
| SGD | 19.92 / 7.77 | 48.59 / 29.46 |
| Truncated gradient | 18.19 / 8.37 | 54.19 / 14.74 |
| Stabilized (authors' min rule) | 12.00 / 6.58 | 1.00 / 1.98 |

The ordering of the paper's main claim reproduces (stabilized is sparsest and has the lowest error). The absolute numbers do not, and the data differs from the paper's (7,751 vs 20,000 features).

## Ledger items to fix
C-DESIGN-ADAPTIVE_BURST_SIZE (formula wrong: paper has `ceil(K_0 log(1/(alpha d_{s-1})))`), C-DESIGN-GRAVITY_SCHEDULE (garbled), a new claim for the soft-threshold formula, code facts for the truncation operators, and a note that the code does not implement g0·k̃. Details: `ledger-feedback.md`.

## Limits
- One function and one dataset; hinge loss only (the logistic stabilized code does not run as shipped).
- Blind for part 1: the paper was opened only after the freeze. I may remember the paper from training.
- `reference.py` is my own mapping onto the authors' function; not scored is not a pass.
- Part 2 used the authors' example settings, not the paper's tuned ones, on a different Dexter file; the numbers are not directly comparable. I patched one crash in a copy of the authors' file.
- Paper facts come from the arXiv PDF text and a subagent's reading of the HTML version; I spot-checked the key ones in the PDF (g = g0·k̃, K_s formula, Dexter rows of Tables 2 and 3, gravity schedule). Other table values are not independently checked.
- Your homework's parts 1 and 2 (choosing the paper and documenting how the ledger was built) are not covered here.
