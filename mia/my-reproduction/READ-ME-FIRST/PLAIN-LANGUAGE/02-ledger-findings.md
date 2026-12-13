# What the evidence ledger got right and wrong

The evidence ledger was used to design a small test of “informative truncation.” Later, the author checked the paper and the released code. The main finding is that the paper and released code do not implement the same idea in this area.

## The central mismatch

The paper says that each feature should receive a different amount of shrinkage. A feature that had more informative updates in a training burst should receive more shrinkage. In simplified form, the amount removed is:

`learning rate × base gravity × that feature's update count`

The released code does not apply this per-feature rule. One of its operators applies the same shrinkage to every feature; another keeps or removes weights based on their rank or quantile. It does compute a count related to nonzero features, but does not use it to set feature-specific shrinkage.

## Missing details in the ledger

The ledger called the operation a soft threshold but did not spell out the calculation. The implementation therefore used the standard rule: reduce a weight toward zero by its threshold, and stop at zero rather than crossing it.

The ledger also contained a garbled statement about the gravity schedule. Checking the paper clarified that the base gravity at the end of a burst is `learning rate × base gravity`, and the feature-specific amount multiplies that by the feature's count.

## A formula that was actually wrong

The ledger's adaptive-burst-size formula was incorrect even though it was marked as proven. The correct idea is to take the ceiling of a base burst size multiplied by the logarithm of the inverse of `alpha × the previous fraction of selected features`.

## What should be fixed in the ledger

- State the soft-threshold formula explicitly.
- Correct and clarify the gravity schedule.
- Correct the adaptive-burst-size formula.
- Record what the released code actually does, including its quantile-based truncation.
- Flag the paper-versus-code difference as a question for the authors.

## Bottom line

The ledger was close enough to support a useful small test, but not complete enough to guarantee a faithful implementation. The later review suggests the ledger follows the paper more closely than the released code, yet fails to document that distinction.
