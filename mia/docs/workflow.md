# Claim-ledger and AI workflow

## Construction

Ledger Lab created the initial claim ledger from the selected paper and released code. `source.json` records the source metadata.

The generated files are:

- `ledger.yaml` and `ledger-v1.yaml`
- `method_digest.md`, `transfer-card.md`, and `reuse-checklist.md`
- `code-map.md`
- `adversary-round1.json`
- `stats.json`

The ledger has 37 claims and 12 assumptions. It assigns statuses, cites source locations and quotations, records dependencies, and includes an adversarial review.

`stats.json` reports ten adversarial challenges and one status change after that review.

## Reproduction workflow

1. Read the generated digest. Select informative truncation as a small test target.
2. Specify a Python function from the ledger. Do this before you read the paper or released code. Freeze the function and cases in `frozen.json`.
3. Compare the frozen function with the closest released operator. Score only cases that the code can express. Mark all other cases as `not scored`.
4. Build a separate R driver for the Dexter example. Keep the authors' files unchanged. Apply a one-line fix only to a copied file.
5. Run seeds 1 through 50 for standard SGD, truncated gradient, and stabilized truncated SGD. Save row-level results in a CSV file. Save the execution log.
6. Audit the ledger, source code, and output files. Record corrections in `ERRATUM.md`. Record code facts in `code-map.md`.

## Decisions that affect interpretation

- The function-level test checks one formula. It is not a complete implementation of the method.
- The released code has no counter-weighted, per-feature truncation operator. Five cases therefore remain unscored.
- The released stabilized method selects the lowest test error over bursts and chains. The project also reports a last-burst value.
- Dexter data and settings differ between the supplied release and the paper. The empirical result is qualitative, not an exact numerical reproduction.

## Audit trail

The project keeps the generated ledger unchanged. Some claims in it are incorrect or incomplete. `ERRATUM.md` records the reviewed corrections. This separation shows what the automated workflow produced before human review.
