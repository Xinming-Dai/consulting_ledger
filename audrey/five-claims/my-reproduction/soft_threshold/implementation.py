def soft_threshold(w, g):
    """Apply the assumed rule in plan.md once to the supplied weights."""
    amounts = g if isinstance(g, list) else [g] * len(w)
    updated = []
    for weight, amount in zip(w, amounts):
        if weight > amount:
            updated.append(weight - amount)
        elif weight < -amount:
            updated.append(weight + amount)
        else:
            updated.append(0.0)
    return updated
