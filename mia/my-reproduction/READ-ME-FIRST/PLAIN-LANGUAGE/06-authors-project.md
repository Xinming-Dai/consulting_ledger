# The authors' original code project

This is an R implementation accompanying the paper *Stabilized Sparse Online Learning for Sparse Data*.

## What it contains

- An implementation for hinge-loss classification.
- An implementation for logistic-loss classification.
- Helper functions for ordinary SGD, truncated-gradient SGD, and related utilities.
- An example experiment using the Dexter dataset.
- The Dexter dataset itself.

The main algorithm files are in `authors-code/lib/`. The intended example entry point is `authors-code/main.R`.

## What to know before running it

The project is a research-code release rather than a polished package. Its original example script assumes a particular directory layout and includes several errors that prevent it from running as-is. The reproduction therefore used a separate driver and a minimally patched copy of one algorithm file.

The project also includes an animated figure illustrating how the stabilized method gradually identifies a small set of useful features.
