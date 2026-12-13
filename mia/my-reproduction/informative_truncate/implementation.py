"""Informative truncation of one burst, written from plan.md only."""
import numpy as np


def informative_truncate(w, counters, g0, eta):
    w = np.asarray(w, dtype=float)
    k = np.asarray(counters, dtype=float)
    if w.shape != k.shape:
        raise ValueError("w and counters must have the same shape")
    if g0 < 0 or eta < 0 or np.any(k < 0):
        raise ValueError("g0, eta and counters must be >= 0")
    gravity = eta * g0 * k                       # R1, R2: feature-specific gravity
    return np.sign(w) * np.maximum(np.abs(w) - gravity, 0.0)   # R3, R4: soft-threshold
