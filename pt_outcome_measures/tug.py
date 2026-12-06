"""Timed Up and Go (TUG).

Time in seconds to stand from a chair, walk 3 m, turn, walk back and sit.

Fall-risk cutoff of 13.5 s is for community-dwelling older adults
(Shumway-Cook A et al. Phys Ther. 2000;80(9):896-903). Cutoffs differ
between populations, so check the right one for your patient.
"""

FALL_RISK_CUTOFF = 13.5  # seconds


def score_tug(seconds, cutoff=FALL_RISK_CUTOFF):
    """Return the TUG time and whether it is at or above the fall-risk cutoff."""
    if not isinstance(seconds, (int, float)) or seconds <= 0:
        raise ValueError(f"TUG time must be a positive number of seconds, got {seconds!r}")
    return {
        "seconds": float(seconds),
        "cutoff": cutoff,
        "increased_fall_risk": seconds >= cutoff,
    }
