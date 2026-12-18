"""Deterministic comparisons for the illustration in plan.md."""

FUNCTION = "selection_probability"
RTOL = 1e-12
ATOL = 1e-12

CASES = [
    {
        "id": "current_only",
        "inputs": {"truncation_count": 5, "selected_count": 2},
    },
    {
        "id": "earlier_none_selected",
        "inputs": {
            "truncation_count": 5,
            "selected_count": 2,
            "carried_truncation_count": 3,
            "carried_selected_count": 0,
        },
    },
    {
        "id": "earlier_all_selected",
        "inputs": {
            "truncation_count": 5,
            "selected_count": 2,
            "carried_truncation_count": 3,
            "carried_selected_count": 3,
        },
    },
    {
        "id": "both_stages_mixed",
        "inputs": {
            "truncation_count": 5,
            "selected_count": 2,
            "carried_truncation_count": 4,
            "carried_selected_count": 3,
        },
    },
    {
        "id": "one_current_observation",
        "inputs": {
            "truncation_count": 1,
            "selected_count": 1,
            "carried_truncation_count": 3,
            "carried_selected_count": 1,
        },
    },
    {
        "id": "earlier_only",
        "inputs": {
            "truncation_count": 0,
            "selected_count": 0,
            "carried_truncation_count": 3,
            "carried_selected_count": 2,
        },
    },
    {
        "id": "never_selected",
        "inputs": {"truncation_count": 4, "selected_count": 0},
    },
    {
        "id": "always_selected",
        "inputs": {"truncation_count": 4, "selected_count": 4},
    },
    {
        "id": "no_observations",
        "inputs": {"truncation_count": 0, "selected_count": 0},
    },
]
