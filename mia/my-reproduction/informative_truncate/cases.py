"""Frozen test cases for informative_truncate. Tolerance is tight: the function is a closed-form formula, not iterative."""
import numpy as np

FUNCTION = "informative_truncate"
RTOL = 1e-9
ATOL = 1e-12


def _random_case(seed, d, kmax, sparse_frac=0.0):
    rs = np.random.RandomState(seed)
    w = rs.randn(d)
    w[rs.rand(d) < sparse_frac] = 0.0
    return {"w": w.tolist(), "counters": rs.randint(0, kmax + 1, size=d).tolist()}


CASES = [
    # hand example: both weights 0.5, gravity 0.01 per update; 8 updates -> 0.42, 1 update -> 0.49
    {"id": "hand_example", "inputs": {"w": [0.5, 0.5], "counters": [8, 1], "g0": 0.01, "eta": 1.0}},
    # features never updated in the burst must not move
    {"id": "zero_counters", "inputs": {"w": [0.3, -0.7, 1.2], "counters": [0, 0, 0], "g0": 0.5, "eta": 0.1}},
    # gravity larger than the weight: truncated to exactly 0, not past it
    {"id": "overshoot_to_zero", "inputs": {"w": [0.05, -0.05, 2.0], "counters": [10, 10, 1], "g0": 1.0, "eta": 0.1}},
    # negative weights keep their sign
    {"id": "negative_weights", "inputs": {"w": [-1.0, -0.2, -0.6], "counters": [3, 1, 2], "g0": 0.1, "eta": 1.0}},
    # |w| equal to gravity: result 0
    {"id": "exact_threshold", "inputs": {"w": [0.5, -0.25], "counters": [5, 5], "g0": 0.1, "eta": 1.0}},
    # all counters equal to K: informative truncation reduces to uniform truncation
    {"id": "uniform_counters_K", "inputs": {"w": [1.0, -0.4, 0.05, 0.0], "counters": [4, 4, 4, 4], "g0": 0.05, "eta": 0.5}},
    # zero base gravity: no change
    {"id": "g0_zero", "inputs": {"w": [0.9, -0.1], "counters": [7, 2], "g0": 0.0, "eta": 0.3}},
    # an already-zero weight stays zero
    {"id": "zero_weight_with_counter", "inputs": {"w": [0.0, 0.8], "counters": [6, 6], "g0": 0.05, "eta": 1.0}},
    # random, dense, d = 50, counters up to K = 20
    {"id": "random_d50", "inputs": {**_random_case(0, 50, 20), "g0": 0.02, "eta": 0.5}},
    # random, 80% of the weights already zero, d = 200
    {"id": "random_d200_sparse", "inputs": {**_random_case(1, 200, 30, sparse_frac=0.8), "g0": 0.01, "eta": 1.0}},
]
