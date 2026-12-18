FUNCTION = "soft_threshold"
RTOL = 1e-12
ATOL = 1e-14

CASES = [
    {
        "id": "mixed_signs",
        "inputs": {"w": [-4.0, -0.125, 0.0, 1.0, 2.75], "g": 0.5},
    },
    {
        "id": "exact_boundaries",
        "inputs": {"w": [-1.25, 1.25], "g": 1.25},
    },
    {
        "id": "zero_amount",
        "inputs": {"w": [0.0, -2.0, 3.5], "g": 0.0},
    },
    {
        "id": "all_below_threshold",
        "inputs": {"w": [-1.5, 0.0, 0.5], "g": 2.0},
    },
    {
        "id": "near_both_boundaries",
        "inputs": {"w": [-1.000001, -0.999999, 0.999999, 1.000001], "g": 1.0},
    },
    {
        "id": "different_amounts_for_equal_weights",
        "inputs": {"w": [2.0, 2.0, 2.0, 2.0], "g": [0.0, 0.5, 2.0, 2.5]},
    },
    {
        "id": "mixed_signs_and_amounts",
        "inputs": {"w": [-2.0, 3.0, -0.5, 0.125, 0.0], "g": [0.5, 1.0, 0.5, 0.25, 0.0]},
    },
    {
        "id": "repeated_common_amount",
        "inputs": {"w": [-4.0, -0.125, 0.0, 1.0, 2.75], "g": [0.5, 0.5, 0.5, 0.5, 0.5]},
    },
]
