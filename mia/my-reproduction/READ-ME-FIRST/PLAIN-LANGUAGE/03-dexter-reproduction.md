# Dexter experiment: a plain-language account

## What “Dexter” is

Dexter is a high-dimensional text-classification dataset. Each example is a document represented by many possible word or feature indicators. The task is to predict its class. It is useful here because the paper studies algorithms designed to work with sparse data: most possible features are absent in any one example.

## What was run

The project ran the authors' example setup 50 times with different random seeds. It compared:

- standard SGD,
- truncated-gradient SGD, and
- stabilized truncated SGD.

The supplied R code could not run unchanged, so the experiment used a separate driver and a one-line patch in a copied algorithm file. The authors' original source files were not changed.

## Average results from this run

| Method | Test error | Nonzero weights |
|---|---:|---:|
| Standard SGD | 19.92% | 48.59% |
| Truncated-gradient SGD | 18.19% | 54.19% |
| Stabilized truncated SGD | 12.00% | 1.00% |

The stabilized method had both the best error and by far the fewest nonzero weights. That reproduces the main direction of the paper's claim.

## What did not reproduce

The paper reports much lower test errors and different sparsity levels. For example, it reports 6.58% test error for the stabilized method, while this run obtained 12.00%.

This is not a clean like-for-like comparison. The supplied Dexter data has 7,751 features, whereas the paper describes a 20,000-feature version in its table. The available code's settings also differ from those in the paper, especially for baseline methods.

## Important cautions

- The code's stabilized-method score chooses the best test error across many bursts and chains. That uses the test set to select a result, so it is optimistic. Using the last burst instead gives 14.76% rather than 12.00%.
- The truncated-gradient baseline was not sparser than ordinary SGD in this reproduction, unlike in the paper.
- The logistic-loss version of the stabilized code contains another bug and was not run.

## Conclusion

The experiment supports the qualitative claim that the stabilized approach can be both sparse and competitive. It does not independently reproduce the paper's exact benchmark numbers.
