# V2-098 (Submission.signup_status) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.submission.enums import SignupStatus
from pretalx.submission.models.submission import Submission

pytestmark = pytest.mark.unit


def _sub(*, flag=True, req=True, cap=None, count=0, annotated=...):
    attrs = {
        "event": SimpleNamespace(get_feature_flag=lambda k: flag),
        "requires_signup": req,
        "effective_signup_capacity": cap,
        "confirmed_signup_count": count,
    }
    if annotated is not ...:
        attrs["_annotated_signup_status"] = annotated
    return SimpleNamespace(**attrs)


def test_c2_L732_true_annotated():
    """Phủ nhánh L732->L733 (Đúng)."""
    assert Submission.signup_status.func(_sub(annotated=SignupStatus.OPEN)) == SignupStatus.OPEN


def test_c2_L732_false_L734_true_flag_off():
    """Phủ nhánh L732->L734 (Sai) và L734->L735 (Đúng)."""
    assert Submission.signup_status.func(_sub(flag=False)) is None


def test_c2_L734_false_L736_true_not_required():
    """Phủ nhánh L734->L736 (Sai) và L736->L737 (Đúng)."""
    assert Submission.signup_status.func(_sub(flag=True, req=False)) is None


def test_c2_L736_false_L739_true_full():
    """Phủ nhánh L736->L738 (Sai) và L739->L740 (Đúng)."""
    assert Submission.signup_status.func(_sub(flag=True, req=True, cap=5, count=5)) == SignupStatus.FULL


def test_c2_L739_false_open_none_and_below():
    """Phủ nhánh L739->L741 (Sai) cho cả capacity is None và count < capacity."""
    assert Submission.signup_status.func(_sub(flag=True, req=True, cap=None, count=10)) == SignupStatus.OPEN
    assert Submission.signup_status.func(_sub(flag=True, req=True, cap=5, count=4)) == SignupStatus.OPEN
