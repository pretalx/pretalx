# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-198` (`Review.display_score`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_198_Review_display_score.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Điểm đánh giá (self.score) | Số thập phân 2 chữ số (bước nhảy 0.01) | 2.50 | quanh mốc 0: -0.01, 0.00, 0.01; quanh mốc nguyên 1: 0.99, 1.00, 1.01 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Điểm đánh giá (self.score) | P1: Giá trị None (trả về "×"); P2: Số nguyên hoặc số thập phân có phần lẻ bằng 0 (trả về chuỗi số nguyên); P3: Số thập phân có phần lẻ khác 0 (giữ nguyên phần thập phân) | P4: Chuỗi không phải số (ném ValueError) |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-198-BB-01` | Phân hoạch | self.score: P1 | self.score = None | Review.display_score.func(self) | × | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-02` | Phân hoạch | self.score: P2 (dương) | self.score = Decimal('3.00') | Review.display_score.func(self) | 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-03` | Phân hoạch | self.score: P2 (âm) | self.score = -2.0 | Review.display_score.func(self) | -2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-04` | Phân hoạch | self.score: P3 (dương) | self.score = Decimal('2.5') | Review.display_score.func(self) | 2.5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-05` | Phân hoạch | self.score: P3 (âm) | self.score = Decimal('-0.75') | Review.display_score.func(self) | -0.75 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-06` | Phân hoạch | self.score: P4 (Invalid) | self.score = 'abc' | Review.display_score.func(self) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-07` | Cận biên | self.score = -0.01 (0 - 0.01) | self.score = Decimal('-0.01') | Review.display_score.func(self) | -0.01 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-08` | Biên | self.score = 0.00 (biên 0) | self.score = Decimal('0.00') | Review.display_score.func(self) | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-09` | Cận biên | self.score = 0.01 (0 + 0.01) | self.score = Decimal('0.01') | Review.display_score.func(self) | 0.01 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-10` | Cận biên | self.score = 0.99 (1 - 0.01) | self.score = Decimal('0.99') | Review.display_score.func(self) | 0.99 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-11` | Biên | self.score = 1.00 (biên nguyên 1) | self.score = Decimal('1.00') | Review.display_score.func(self) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-198-BB-12` | Cận biên | self.score = 1.01 (1 + 0.01) | self.score = Decimal('1.01') | Review.display_score.func(self) | 1.01 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_198_Review_display_score.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_198_Review_display_score.py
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
```
