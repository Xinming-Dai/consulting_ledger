# One application of soft thresholding

`soft_threshold(w, g) -> list[float]`

The target is the operation named in `method_digest.md` [C-DESIGN-SoftThresholding, ASSERTED]. The digest lists this claim under “Not established”. This plan tests one interpretation. All identifiers and statuses below refer to that digest.

1. Take the current weight vector `w` when the caller has decided to apply the update. The digest mentions applying it every K iterations [C-DESIGN-SoftThresholding, ASSERTED]. One call performs one update. The caller handles timing.
2. Take `g` as a nonnegative amount shared by all weights or a list of nonnegative amounts, one for each weight in order. The shared amount is motivated by the L1 penalty, which sums absolute weights and multiplies by g [A-DESIGN-L1Reg, explicit]. The list lets the caller vary the amount by feature [A-DESIGN-InfoQuant, explicit] [A-DESIGN-LinearShrinkageRelation, implicit]. These input choices are assumptions.
3. Use the following assumed rule for the named operation [C-DESIGN-SoftThresholding, ASSERTED]. For each weight, subtract its amount if the weight exceeds that amount. Add its amount if the weight is below the negative of that amount. Otherwise return zero, including at both boundaries. This keeps each weight from crossing zero.
4. Return a new list in the input order, with one number per weight. Leave inputs unchanged. This is a local interface choice for the vector update [C-DESIGN-SoftThresholding, ASSERTED].

Check mixed signs, exact and nearby boundaries, zero amount, amounts larger than the weights' magnitudes, and different amounts for equal weights. The cases exercise only this rule. They cannot establish a claim about training.
