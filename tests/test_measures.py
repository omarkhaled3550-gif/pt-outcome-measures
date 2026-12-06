import pytest

from pt_outcome_measures import score_berg, score_lefs, score_odi, score_tug
from pt_outcome_measures.lefs import lefs_change_is_meaningful


def test_lefs_full_score():
    assert score_lefs([4] * 20)["total"] == 80


def test_lefs_percent():
    assert score_lefs([2] * 20)["percent_function"] == 50.0


def test_lefs_rejects_missing_item():
    with pytest.raises(ValueError):
        score_lefs([4] * 19 + [None])


def test_lefs_mcid():
    assert lefs_change_is_meaningful(40, 49)
    assert not lefs_change_is_meaningful(40, 48)


def test_odi_all_answered():
    result = score_odi([2] * 10)
    assert result["percent"] == 40.0
    assert result["band"] == "moderate disability"


def test_odi_one_missing():
    result = score_odi([5] * 9 + [None])
    assert result["percent"] == 100.0


def test_odi_too_many_missing():
    with pytest.raises(ValueError):
        score_odi([1] * 8 + [None, None])


def test_tug_cutoff():
    assert score_tug(13.5)["increased_fall_risk"]
    assert not score_tug(10)["increased_fall_risk"]


def test_tug_rejects_bad_time():
    with pytest.raises(ValueError):
        score_tug(-2)


def test_berg_bands():
    assert score_berg([4] * 14)["fall_risk"] == "low"
    assert score_berg([2] * 14)["fall_risk"] == "medium"  # 28
    assert score_berg([1] * 14)["fall_risk"] == "high"  # 14


def test_berg_rejects_out_of_range():
    with pytest.raises(ValueError):
        score_berg([5] + [4] * 13)
