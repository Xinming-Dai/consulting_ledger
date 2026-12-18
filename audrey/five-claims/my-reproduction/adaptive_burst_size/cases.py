FUNCTION = "adaptive_burst_size"
RTOL = 0
ATOL = 0

CASES = [
    {"id": "one_feature", "inputs": {"K0": 10, "alpha": 1, "previous_size": 1}},
    {"id": "nine_features", "inputs": {"K0": 10, "alpha": 1, "previous_size": 9}},
    {"id": "same_product", "inputs": {"K0": 10, "alpha": 0.5, "previous_size": 2}},
    {"id": "below_half", "inputs": {"K0": 5, "alpha": 0.64, "previous_size": 1}},
    {"id": "above_half", "inputs": {"K0": 5, "alpha": 0.65, "previous_size": 1}},
    {"id": "empty_set", "inputs": {"K0": 10, "alpha": 1, "previous_size": 0}},
    {"id": "small_positive", "inputs": {"K0": 2, "alpha": 0.125, "previous_size": 1}},
    {"id": "tiny_alpha", "inputs": {"K0": 10, "alpha": 1e-18, "previous_size": 1}},
    {"id": "large_set", "inputs": {"K0": 25, "alpha": 0.01, "previous_size": 100000}},
]
