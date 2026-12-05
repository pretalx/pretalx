# V2-394 · `Submission.does_accept_feedback` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 598–602)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_394_Submission_does_accept_feedback.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.slot.start``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.slot``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.slot.start`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `slot.start == now()`, `now() - 1s`, `now() + 1s` | Xét biên mạnh (OFAT) |
| ``self.slot`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-394-BB-05 | Biên | `slot.start == now()` (`2026-06-01 12:00:00`) | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 12:00:00` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-06 | Cận biên | `slot.start = now() - 1 giây` (`2026-06-01 11:59:59`) | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 11:59:59` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-07 | Cận biên | `slot.start = now() + 1 giây` (`2026-06-01 12:00:01`) | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 12:00:01` | `False` | Đúng như kết quả mong đợi | Pass |
