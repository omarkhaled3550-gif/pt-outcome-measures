"""Oswestry Disability Index (ODI).

10 sections, each scored 0-5. Score = sum / (5 x sections answered) x 100.
Higher means more disability. The questionnaire text itself is copyrighted
and is not included here; this module only does the scoring.

Reference: Fairbank JC, Pynsent PB. Spine. 2000;25(22):2940-2952.
"""

from ._validate import check_items

MCID = 10  # percentage points, commonly cited (Ostelo et al. 2008)

BANDS = [
    (20, "minimal disability"),
    (40, "moderate disability"),
    (60, "severe disability"),
    (80, "crippled"),
    (100, "bed-bound or exaggerating symptoms"),
]


def score_odi(sections):
    """Return the ODI percent score and its interpretation band.

    sections: list of 10 values, each 0-5, or None for an unanswered section.
    At least 9 sections must be answered.
    """
    check_items(sections, 10, 0, 5, "ODI")
    answered = [v for v in sections if v is not None]
    if len(answered) < 9:
        raise ValueError("ODI: at least 9 of 10 sections must be answered")
    percent = round(sum(answered) / (5 * len(answered)) * 100, 1)
    band = next(label for limit, label in BANDS if percent <= limit)
    return {"percent": percent, "band": band, "mcid": MCID}
