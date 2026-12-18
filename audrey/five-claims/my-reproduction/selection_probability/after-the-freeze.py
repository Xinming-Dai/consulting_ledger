"""Additional illustration of Eq. (16) from Ma and Zheng, p. 24.
https://arxiv.org/pdf/1604.06498#page=24

Use the printed nonzero indicator. Treat the denominator as feature specific.
To align units, suppose each counted burst supplies one eligible update.
Previous counts here are totals before the paper's test for carrying them.
These assumptions were made after the freeze. No direct R equivalent exists.
"""


def printed_selection(truncation_count, selected_count, carried_truncation_count=0,
                      carried_selected_count=0, *, delta):
    count = truncation_count
    nonzero = selected_count
    if carried_truncation_count < delta:
        count += carried_truncation_count
        nonzero += carried_selected_count
    return nonzero / count if count > delta else 1.0


if __name__ == "__main__":
    # Equality at either boundary is important in the printed expression.
    assert printed_selection(5, 2, 3, 0, delta=3) == 2/5
    assert printed_selection(5, 2, 3, 0, delta=4) == 2/8
    assert printed_selection(4, 0, delta=4) == 1
    assert printed_selection(0, 0, delta=0) == 1
    print("Checks of both strict inequalities passed.")
