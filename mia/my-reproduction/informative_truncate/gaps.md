# Gaps: what the ledger left out or left unclear

Where I filled a gap from general knowledge, it says so.

| # | Gap | What I did | Source of the choice |
|---|---|---|---|
| G1 | The digest says "adaptive soft-threshold (gravity)" and "feature-specific gravity proportional to the number of informative updates", but never writes the truncation formula. | Used the standard soft-threshold: w_j -> sign(w_j) * max(|w_j| - G_j, 0). | **General knowledge** (not the ledger). |
| G2 | Not stated whether the gravity at a truncation step is exactly eta * g0 * k̃_j, or has another constant. The schedule line gives g_t = eta * g0 at the burst end, and Lemma 2 contrasts k̃ with K. | Took G_j = eta * g0 * k̃_j. | Inference from C-DESIGN-GRAVITY_SCHEDULE and C-THM-LEMMA2_INFORMATIVE_TRUNCATION; the digest does not state it. |
| G3 | "Informative update" is not defined in the digest beyond the gradient indicator 1(|x_tj| > 0). Not stated whether a counter can also include accumulated counts across stages (kappa_s, b_s). | The function takes counters as an input. It does not compute them. | Design choice to keep the function small. |
| G4 | Not stated whether truncation may take a weight past zero (clip at 0) or stop at 0. | Clip at exactly 0. | **General knowledge** (truncated-gradient style). |
| G5 | No input validation is described: negative g0 or eta, length mismatch, counters above K. | Raise ValueError for length mismatch or negative counters, g0, eta. Do not check counters against K. | **General knowledge** / my choice. The authors' code may behave differently (for example silently accept). |
| G6 | Return type and in-place or copy behaviour are not described. | Return a new float numpy array and do not modify the input. | My choice. |
| G7 | The role of the learning rate eta in the truncation step is only visible through "g_t = eta * g0". Whether the authors' function takes eta and g0 separately or a single gravity value is unknown (code-map has no code facts). | Take eta and g0 as separate arguments. | My choice. A different signature means `reference.py` must adapt it. |
| G8 | The order of operations (truncate after the K-th gradient step, or before) is not stated. | The function only truncates. The caller decides when. | My choice. |
