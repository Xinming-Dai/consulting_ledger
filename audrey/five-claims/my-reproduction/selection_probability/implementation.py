def selection_probability(
    truncation_count: int,
    selected_count: int,
    carried_truncation_count: int = 0,
    carried_selected_count: int = 0,
) -> float:
    """Estimate how often one feature stays nonzero, as illustrated in plan.md."""
    for count in (
        truncation_count,
        selected_count,
        carried_truncation_count,
        carried_selected_count,
    ):
        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError("Each count must be an integer, excluding booleans.")

    if not 0 <= selected_count <= truncation_count:
        raise ValueError("Current counts must satisfy 0 <= selected_count <= truncation_count.")
    if not 0 <= carried_selected_count <= carried_truncation_count:
        raise ValueError(
            "Earlier counts must satisfy 0 <= carried_selected_count <= carried_truncation_count."
        )

    if truncation_count + carried_truncation_count == 0:
        return 0.0
    return (selected_count + carried_selected_count) / (
        truncation_count + carried_truncation_count
    )
