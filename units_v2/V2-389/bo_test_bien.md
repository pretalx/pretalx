# V2-389 · `ReviewPhase.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/review.py` (dòng 266–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_389_ReviewPhase_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.start``, ``self.end``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.start`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `start == end`, `end = start - 1s`, `end = start + 1s` | Xét biên mạnh (OFAT) |
| ``self.end`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `end == start`, `end = start - 1s`, `end = start + 1s` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-389-BB-06 | Biên | `end == start` (`2026-06-01 12:00:00`) | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-01 12:00:00` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-07 | Cận biên | `end = start - 1 giây` (`2026-06-01 11:59:59`) | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-01 11:59:59` | `ValidationError` tại trường `"end"` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-08 | Cận biên | `end = start + 1 giây` (`2026-06-01 12:00:01`) | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-01 12:00:01` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
