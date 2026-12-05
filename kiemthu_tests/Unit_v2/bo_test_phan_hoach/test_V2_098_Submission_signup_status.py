# V2-098 (Submission.signup_status) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.submission.enums import SignupStatus
from pretalx.submission.models.submission import Submission

pytestmark = pytest.mark.unit


def _make_sub(*, flag=True, requires_signup=True, capacity=None, confirmed=0, annotated=...):
    get_flag = MagicMock(return_value=flag)
    attrs = {
        "event": SimpleNamespace(get_feature_flag=get_flag),
        "requires_signup": requires_signup,
        "effective_signup_capacity": capacity,
        "confirmed_signup_count": confirmed,
    }
    if annotated is not ...:
        attrs["_annotated_signup_status"] = annotated
    return SimpleNamespace(**attrs), get_flag


def test_V2_098_BB_01_annotated_status_full():
    sub, get_flag = _make_sub(annotated=SignupStatus.FULL)
    assert Submission.signup_status.func(sub) == SignupStatus.FULL
    get_flag.assert_not_called()


def test_V2_098_BB_02_annotated_status_none():
    sub, get_flag = _make_sub(annotated=None)
    assert Submission.signup_status.func(sub) is None
    get_flag.assert_not_called()


def test_V2_098_BB_03_feature_flag_disabled_returns_none():
    sub, get_flag = _make_sub(flag=False)
    assert Submission.signup_status.func(sub) is None
    get_flag.assert_called_once_with("attendee_signup")


def test_V2_098_BB_04_requires_signup_false_returns_none():
    sub, _ = _make_sub(flag=True, requires_signup=False)
    assert Submission.signup_status.func(sub) is None


def test_V2_098_BB_05_unlimited_capacity_returns_open():
    sub, _ = _make_sub(flag=True, requires_signup=True, capacity=None, confirmed=50)
    assert Submission.signup_status.func(sub) == SignupStatus.OPEN


def test_V2_098_BB_06_below_capacity_returns_open():
    sub, _ = _make_sub(flag=True, requires_signup=True, capacity=20, confirmed=5)
    assert Submission.signup_status.func(sub) == SignupStatus.OPEN


def test_V2_098_BB_07_above_capacity_returns_full():
    sub, _ = _make_sub(flag=True, requires_signup=True, capacity=20, confirmed=25)
    assert Submission.signup_status.func(sub) == SignupStatus.FULL
