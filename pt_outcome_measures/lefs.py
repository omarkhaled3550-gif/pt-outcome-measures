"""Lower Extremity Functional Scale (LEFS).

20 items, each scored 0 (extreme difficulty / unable) to 4 (no difficulty).
Total is 0-80; higher means better function.

Reference: Binkley JM et al. Phys Ther. 1999;79(4):371-383.
"""

from ._validate import check_items

MCID = 9  # points, Binkley et al. 1999


def score_lefs(items):
    """Return the LEFS total and percent of maximum function.

    items: list of 20 whole numbers from 0 to 4. All items must be answered.
    """
    check_items(items, 20, 0, 4, "LEFS")
    if any(v is None for v in items):
        raise ValueError("LEFS: all 20 items must be answered")
    total = sum(items)
    return {
        "total": total,
        "max": 80,
        "percent_function": round(total / 80 * 100, 1),
        "mcid": MCID,
    }


def lefs_change_is_meaningful(before, after):
    """True if the change between two LEFS totals reaches the MCID."""
    return abs(after - before) >= MCID
