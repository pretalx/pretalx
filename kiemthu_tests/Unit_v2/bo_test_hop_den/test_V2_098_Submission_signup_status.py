"""V2-098 (Submission.signup_status) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.effective_signup_capacity, self.confirmed_signup_count
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._annotated_signup_status, self.event.get_feature_flag("attendee_signup"), self.requires_signup
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.submission.enums import SignupStatus
from pretalx.submission.models.submission import Submission

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_sub_bva(capacity, confirmed):
    return SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        requires_signup=True,
        effective_signup_capacity=capacity,
        confirmed_signup_count=confirmed,
    )

def test_V2_098_BB_08_confirmed_capacity_minus_1():
    assert Submission.signup_status.func(_make_sub_bva(10, 9)) == SignupStatus.OPEN

def test_V2_098_BB_09_confirmed_equals_capacity():
    assert Submission.signup_status.func(_make_sub_bva(10, 10)) == SignupStatus.FULL

def test_V2_098_BB_10_confirmed_capacity_plus_1():
    assert Submission.signup_status.func(_make_sub_bva(10, 11)) == SignupStatus.FULL

def test_V2_098_BB_11_zero_capacity_zero_confirmed():
    assert Submission.signup_status.func(_make_sub_bva(0, 0)) == SignupStatus.FULL

def test_V2_098_BB_12_zero_capacity_one_confirmed():
    assert Submission.signup_status.func(_make_sub_bva(0, 1)) == SignupStatus.FULL

def test_V2_098_BB_13_one_capacity_zero_confirmed():
    assert Submission.signup_status.func(_make_sub_bva(1, 0)) == SignupStatus.OPEN
