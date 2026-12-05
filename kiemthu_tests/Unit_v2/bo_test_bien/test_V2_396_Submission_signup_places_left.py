"""V2-396 (Submission.signup_places_left) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.effective_signup_capacity`, `self.confirmed_signup_count` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def test_V2_396_BB_05_boundary_zero_capacity():
    sub = SimpleNamespace(effective_signup_capacity=0, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) == 0


def test_V2_396_BB_06_near_boundary_capacity_one():
    sub = SimpleNamespace(effective_signup_capacity=1, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) == 1


def test_V2_396_BB_07_boundary_count_equals_capacity():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=10)
    assert Submission.signup_places_left.func(sub) == 0


def test_V2_396_BB_08_near_boundary_count_capacity_minus_1():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=9)
    assert Submission.signup_places_left.func(sub) == 1


def test_V2_396_BB_09_near_boundary_count_capacity_plus_1():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=11)
    assert Submission.signup_places_left.func(sub) == 0
