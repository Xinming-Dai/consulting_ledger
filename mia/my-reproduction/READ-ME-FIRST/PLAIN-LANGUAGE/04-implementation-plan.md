# Plan for the `informative_truncate` function

This document describes a deliberately small function that performs one truncation step after a burst of learning. It is not the complete stabilized-SGD algorithm.

## Inputs and output

`informative_truncate(weights, counters, base_gravity, learning_rate)` returns a new weight vector with some values shrunk toward zero.

- `weights` is the current weight for each feature.
- `counters` tells how many informative updates each feature received during the burst.
- `base_gravity` controls the basic strength of the shrinkage.
- `learning_rate` scales that strength.

## Intended behavior

Each feature gets its own threshold:

`threshold for a feature = learning rate × base gravity × that feature's counter`

The function then reduces the magnitude of each weight by that threshold. A positive weight moves down toward zero, a negative weight moves up toward zero, and a value never crosses past zero. A feature whose counter is zero is left unchanged.

## What this does not cover

The function does not decide when a burst ends, compute counters, select stable features, adjust the burst size, adjust gravity over time, or handle rejection-rate annealing. It only applies the final, per-feature shrinkage once the caller supplies the counters.

## Guardrails

The implementation checks that `weights` and `counters` have the same length and that counts, gravity, and learning rate are nonnegative. It cannot check whether a count is larger than the burst length because the burst length is not an input.
