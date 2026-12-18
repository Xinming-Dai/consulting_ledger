"""Fixed inputs for the base gravity calculation. Numeric results are exactly zero."""

FUNCTION = "adaptive_gravity"
RTOL = 0.0
ATOL = 0.0

CASES = [
    {
        "id": "mixed_signs_and_counts",
        "inputs": {"weights": [1.2, -0.05, 0.6, -3.0], "counts": [2, 3, 1, 4], "beta_s": 0.5},
    },
    {
        "id": "equal_counts",
        "inputs": {"weights": [1.2, -0.05, 0.6, -3.0], "counts": [2, 2, 2, 2], "beta_s": 0.5},
    },
    {
        "id": "tied_magnitudes",
        "inputs": {"weights": [-0.5, 0.5, -0.5, 2.0], "counts": [1, 1, 1, 1], "beta_s": 0.75},
    },
    {
        "id": "zero_target",
        "inputs": {"weights": [1e-14, -1.0], "counts": [3, 3], "beta_s": 0.0},
    },
    {
        "id": "unit_target_all_zero",
        "inputs": {"weights": [0.0, 0.0, 0.0], "counts": [1, 2, 3], "beta_s": 1.0},
    },
    {
        "id": "exactly_at_target",
        "inputs": {"weights": [0.0, 0.2, -0.7, 3.0], "counts": [2, 2, 2, 2], "beta_s": 0.25},
    },
    {
        "id": "target_too_low",
        "inputs": {"weights": [0.0, 0.2, -0.7, 3.0], "counts": [2, 2, 2, 2], "beta_s": 0.24},
    },
    {
        "id": "zero_weight_absent",
        "inputs": {"weights": [0.0, 0.2, -0.7, 3.0], "counts": [0, 2, 2, 2], "beta_s": 0.24},
    },
    {
        "id": "nonzero_weight_absent",
        "inputs": {"weights": [0.0, 0.2, -0.7, 3.0], "counts": [2, 2, 2, 0], "beta_s": 0.25},
    },
    {
        "id": "all_absent",
        "inputs": {"weights": [0.0, -0.2], "counts": [0, 0], "beta_s": 0.5},
    },
]
