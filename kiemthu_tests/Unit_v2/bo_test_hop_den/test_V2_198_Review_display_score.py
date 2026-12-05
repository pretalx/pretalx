"""V2-198 (Review.display_score) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.score
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from decimal import Decimal
from types import SimpleNamespace
import pytest
from pretalx.submission.models.review import Review

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_198_BB_07_near_boundary_minus_0_01():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("-0.01"))) == "-0.01"

def test_V2_198_BB_08_boundary_zero():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("0.00"))) == "0"

def test_V2_198_BB_09_near_boundary_plus_0_01():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("0.01"))) == "0.01"

def test_V2_198_BB_10_near_boundary_0_99():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("0.99"))) == "0.99"

def test_V2_198_BB_11_boundary_one():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("1.00"))) == "1"

def test_V2_198_BB_12_near_boundary_1_01():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("1.01"))) == "1.01"
