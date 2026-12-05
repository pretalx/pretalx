# V2-198 · `Review.display_score` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/review.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_198_Review_display_score.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.score``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.score``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.score` | P1: `None` → `"×"`; P2: số nguyên hoặc số thập phân có phần thập phân = 0 (vd `Decimal("3.00")`, `0`, `-2.0`) → chuỗi nguyên `str(int(score))`; P3: số thập phân có phần thập phân ≠ 0 (vd `Decimal("2.5")`, `-0.75`) → `str(score)` | P4: chuỗi không phải số (vd `"abc"`) → `ValueError` | quanh 0 (`-0.01`, `0.00`, `0.01`) và quanh số nguyên 1 (`0.99`, `1.00`, `1.01`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-198-BB-01 | self.score: P1 | Đối tượng giả `self` có `score=None` | `Review.display_score.func(self)` | `"×"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-02 | self.score: P2 (dương) | Đối tượng giả `self` có `score=Decimal("3.00")` | `Review.display_score.func(self)` | `"3"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-03 | self.score: P2 (âm) | Đối tượng giả `self` có `score=-2.0` | `Review.display_score.func(self)` | `"-2"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-04 | self.score: P3 (dương) | Đối tượng giả `self` có `score=Decimal("2.5")` | `Review.display_score.func(self)` | `"2.5"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-05 | self.score: P3 (âm) | Đối tượng giả `self` có `score=Decimal("-0.75")` | `Review.display_score.func(self)` | `"-0.75"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-06 | self.score: P4 (Invalid) | Đối tượng giả `self` có `score="abc"` | `Review.display_score.func(self)` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
