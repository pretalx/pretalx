"""V2-098 (Submission.signup_status) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.effective_signup_capacity`, `self.confirmed_signup_count` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-098 (Submission.signup_status) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.submission.enums import SignupStatus
from pretalx.submission.models.submission import Submission

pytestmark = pytest.mark.unit


def _make_sub(capacity, confirmed):
    return SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        requires_signup=True,
        effective_signup_capacity=capacity,
        confirmed_signup_count=confirmed,
    )


def test_V2_098_BB_08_confirmed_capacity_minus_1():
    assert Submission.signup_status.func(_make_sub(10, 9)) == SignupStatus.OPEN


def test_V2_098_BB_09_confirmed_equals_capacity():
    assert Submission.signup_status.func(_make_sub(10, 10)) == SignupStatus.FULL


def test_V2_098_BB_10_confirmed_capacity_plus_1():
    assert Submission.signup_status.func(_make_sub(10, 11)) == SignupStatus.FULL


def test_V2_098_BB_11_zero_capacity_zero_confirmed():
    assert Submission.signup_status.func(_make_sub(0, 0)) == SignupStatus.FULL


def test_V2_098_BB_12_zero_capacity_one_confirmed():
    assert Submission.signup_status.func(_make_sub(0, 1)) == SignupStatus.FULL
