# Claim-ledger and AI workflow

## Construction

The initial claim ledger was created with Ledger Lab from the selected paper and released code. The source metadata is recorded in `source.json`; the resulting artifacts are `ledger.yaml`, `ledger-v1.yaml`, `method_digest.md`, `transfer-card.md`, `reuse-checklist.md`, `code-map.md`, `adversary-round1.json`, and `stats.json`.

The ledger contains 37 claims and 12 assumptions. Its artifacts categorize items by status (`PROVEN`, `SHOWN`, `ASSERTED`, and assumption statuses), cite source locations and quotations, record dependencies, and include an adversarial review. `stats.json` reports ten adversarial challenges and one post-adversary status change.

## Reproduction workflow

1. Read the generated digest and selected informative truncation as a narrow, high-value test target.
2. Specify a small Python function from the ledger before examining the paper or released code. Freeze the function and cases using `frozen.json`.
3. Compare the frozen function to the authors' closest released operator. Score only cases that the code can express; record the remaining cases as `not scored` rather than treating them as passes.
4. Build a separate R driver for the authors' Dexter example. Keep the authors' files unchanged; use a copied one-line patch only to repair the vector/list crash.
5. Run seeds 1–50 for standard SGD, truncated gradient, and stabilized truncated SGD. Save all row-level results in CSV and record the execution log.
6. Audit the ledger, source code, and outputs together. Record corrections in `ERRATUM.md` and code facts in `code-map.md`.

## Intermediate decisions that affect interpretation

- The function-level test is a check of a narrow formula, not a reimplementation of the full method.
- The authors' released code lacks a counter-weighted per-feature truncation operator. Five unsupported cases remain unscored.
- The released stabilized method selects the lowest test error over bursts/chains. The final-burst metric is retained as a less optimistic alternative.
- Differences in Dexter data and settings make the empirical result qualitative rather than an exact numerical reproduction.

## Auditability

The generated ledger is retained unchanged, including the claims later found to be incorrect or incomplete. `ERRATUM.md` provides the reviewed corrections; this separation preserves the ability to assess what the automated workflow produced before human review.
