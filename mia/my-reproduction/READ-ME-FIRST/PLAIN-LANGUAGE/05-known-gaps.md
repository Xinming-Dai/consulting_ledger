# Assumptions behind the small function

The supplied evidence ledger did not completely specify the function, so this implementation made several choices. These choices are documented so they are not mistaken for facts taken directly from the ledger.

## Assumptions based on standard practice

- “Soft threshold” was interpreted as shrinking a weight toward zero and clipping it at zero.
- The feature-specific threshold was interpreted as `learning rate × base gravity × update count`.
- Invalid inputs, such as negative gravity or mismatched vector lengths, cause an error.
- The function returns a new floating-point array instead of modifying the input in place.

## Things intentionally left to the caller

- Counting an “informative update.” The paper connects this to a feature being present in an example, but the exact accounting is not implemented here.
- Choosing when to truncate. This function only applies a truncation when called.
- Deciding whether counters carry over between stages.
- Checking whether counters exceed the burst size; the function does not receive that size.

## Why this matters

These missing details do not necessarily make the small test invalid. They do limit what it proves: it checks one reasonable interpretation of the shrinkage rule, not every operational detail of the full algorithm.
