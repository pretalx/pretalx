# V2-198 · `Review.display_score` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/review.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_198_Review_display_score.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.score``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.score`` | float / Decimal (2 chữ số thập phân) (`ε = 0.01`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | quanh 0 (`-0.01`, `0.00`, `0.01`) và quanh số nguyên 1 (`0.99`, `1.00`, `1.01`) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-198-BB-07 | Cận biên | `self.score = -0.01` (biên 0 - 0.01) | `self.score = Decimal("-0.01")` | `Review.display_score.func(self)` | `"-0.01"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-08 | Biên | `self.score = 0.00` (biên 0) | `self.score = Decimal("0.00")` | `Review.display_score.func(self)` | `"0"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-09 | Cận biên | `self.score = 0.01` (biên 0 + 0.01) | `self.score = Decimal("0.01")` | `Review.display_score.func(self)` | `"0.01"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-10 | Cận biên | `self.score = 0.99` (biên 1 - 0.01) | `self.score = Decimal("0.99")` | `Review.display_score.func(self)` | `"0.99"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-11 | Biên | `self.score = 1.00` (biên nguyên 1) | `self.score = Decimal("1.00")` | `Review.display_score.func(self)` | `"1"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-12 | Cận biên | `self.score = 1.01` (biên 1 + 0.01) | `self.score = Decimal("1.01")` | `Review.display_score.func(self)` | `"1.01"` | Đúng như kết quả mong đợi | Pass |
