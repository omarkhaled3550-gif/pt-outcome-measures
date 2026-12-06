"""Berg Balance Scale (BBS).

14 items, each scored 0-4. Total is 0-56; higher means better balance.

Risk bands as commonly taught: 41-56 low fall risk, 21-40 medium,
0-20 high. Reference: Berg KO et al. Can J Public Health. 1992;83 Suppl 2:S7-11.
"""

from ._validate import check_items


def score_berg(items):
    """Return the Berg total and its fall-risk band.

    items: list of 14 whole numbers from 0 to 4. All items must be answered.
    """
    check_items(items, 14, 0, 4, "Berg")
    if any(v is None for v in items):
        raise ValueError("Berg: all 14 items must be answered")
    total = sum(items)
    if total >= 41:
        risk = "low"
    elif total >= 21:
        risk = "medium"
    else:
        risk = "high"
    return {"total": total, "max": 56, "fall_risk": risk}
