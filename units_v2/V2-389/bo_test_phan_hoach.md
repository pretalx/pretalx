# V2-389 · `ReviewPhase.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/review.py` (dòng 266–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_389_ReviewPhase_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.start``, ``self.end``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.start``, ``self.end``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.start` | P1: `None`; P2: `datetime` với `start <= end` (hoặc `end is None`) | P3: `datetime` với `start > end` (khi `end` khác `None`) | `start == end`, `end = start - 1s`, `end = start + 1s` |
| `self.end` | P1: `None`; P2: `datetime` với `end >= start` (hoặc `start is None`) | P3: `datetime` với `end < start` (khi `start` khác `None`) | `end == start`, `end = start - 1s`, `end = start + 1s` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-389-BB-01 | `start`: P1; `end`: P1 | `super().clean` được stub | `start=None`, `end=None` | Không lỗi, trả về `None`, gọi `super().clean()` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-02 | `start`: P2; `end`: P1 | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=None` | Không lỗi, trả về `None`, gọi `super().clean()` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-03 | `start`: P1; `end`: P2 | `super().clean` được stub | `start=None`, `end=2026-06-02 12:00:00` | Không lỗi, trả về `None`, gọi `super().clean()` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-04 | `start`: P2; `end`: P2 | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-05 12:00:00` | Không lỗi, trả về `None`, gọi `super().clean()` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-05 | `start`: P3; `end`: P3 | `super().clean` được stub | `start=2026-06-05 12:00:00`, `end=2026-06-01 12:00:00` | `ValidationError` tại trường `"end"` với thông báo `"The end of a phase has to be after its start."` | Đúng như kết quả mong đợi | Pass |
