"""V2-396 (Submission.signup_places_left) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.effective_signup_capacity`, `self.confirmed_signup_count` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def test_V2_396_BB_01_unlimited_capacity_returns_none():
    sub = SimpleNamespace(effective_signup_capacity=None, confirmed_signup_count=5)
    assert Submission.signup_places_left.func(sub) is None


def test_V2_396_BB_02_places_remaining():
    sub = SimpleNamespace(effective_signup_capacity=20, confirmed_signup_count=7)
    assert Submission.signup_places_left.func(sub) == 13


def test_V2_396_BB_03_capacity_exact_match():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=10)
    assert Submission.signup_places_left.func(sub) == 0


def test_V2_396_BB_04_over_capacity_clamped_to_zero():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=15)
    assert Submission.signup_places_left.func(sub) == 0
