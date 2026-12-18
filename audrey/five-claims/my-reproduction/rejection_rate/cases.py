FUNCTION = "rejection_rate"
RTOL = 1e-12
ATOL = 1e-12

# Each fraction is the number of excluded features divided by the original 8.
CASES = [
    {"id": "excluded_0", "inputs": {"sparsity": 0 / 8, "beta0": 0.8, "gamma": 1.0}},
    {"id": "excluded_2", "inputs": {"sparsity": 2 / 8, "beta0": 0.8, "gamma": 1.0}},
    {"id": "excluded_4", "inputs": {"sparsity": 4 / 8, "beta0": 0.8, "gamma": 1.0}},
    {"id": "excluded_6", "inputs": {"sparsity": 6 / 8, "beta0": 0.8, "gamma": 1.0}},
    {"id": "excluded_8", "inputs": {"sparsity": 8 / 8, "beta0": 0.8, "gamma": 1.0}},
    {"id": "gamma_negative", "inputs": {"sparsity": 4 / 8, "beta0": 0.8, "gamma": -1.0}},
    {"id": "gamma_zero", "inputs": {"sparsity": 4 / 8, "beta0": 0.8, "gamma": 0.0}},
    {"id": "beta0_zero", "inputs": {"sparsity": 2 / 8, "beta0": 0.0, "gamma": -1.0}},
    {"id": "beta0_one", "inputs": {"sparsity": 6 / 8, "beta0": 1.0, "gamma": -1.0}},
]
