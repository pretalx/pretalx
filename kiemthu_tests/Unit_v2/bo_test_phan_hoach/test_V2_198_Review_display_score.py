"""V2-198 (Review.display_score) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.score` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from decimal import Decimal
from types import SimpleNamespace

import pytest

from pretalx.submission.models.review import Review


def test_V2_198_BB_01_score_none():
    review = SimpleNamespace(score=None)
    assert Review.display_score.func(review) == "×"


def test_V2_198_BB_02_score_positive_whole_decimal():
    review = SimpleNamespace(score=Decimal("3.00"))
    assert Review.display_score.func(review) == "3"


def test_V2_198_BB_03_score_negative_whole_float():
    review = SimpleNamespace(score=-2.0)
    assert Review.display_score.func(review) == "-2"


def test_V2_198_BB_04_score_positive_fractional():
    review = SimpleNamespace(score=Decimal("2.5"))
    assert Review.display_score.func(review) == "2.5"


def test_V2_198_BB_05_score_negative_fractional():
    review = SimpleNamespace(score=Decimal("-0.75"))
    assert Review.display_score.func(review) == "-0.75"


def test_V2_198_BB_06_score_invalid_string_raises():
    review = SimpleNamespace(score="abc")
    with pytest.raises(ValueError):
        Review.display_score.func(review)
