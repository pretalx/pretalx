# V2-317 · `SubmissionValuesMixin.column_prefetches` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 116–129)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_317_SubmissionValuesMixin_column_prefetches.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `columns`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self.event`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `columns` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số cột `len(columns)` = 0, 1; số cột thuộc `slot_columns` = 0, 1, 2 | Xét biên mạnh (OFAT) |
| `self.event` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-317-BB-06 | Biên | `len(columns) = 0` (tập rỗng, 0 cột slot) | `self.event = event` | `column_prefetches(set())` | `[]`, không gọi `current_slots_prefetch` | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-07 | Biên | `len(columns & slot_columns) = 1` (1 cột slot tối thiểu) | `self.event = event`; stub `current_slots_prefetch(event) -> slot_pf` | `column_prefetches({"start"})` | `[slot_pf]`, gọi `current_slots_prefetch` đúng 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-08 | Cận biên | `len(columns & slot_columns) = 2` (min+1 cột slot) | `self.event = event`; stub `current_slots_prefetch(event) -> slot_pf` | `column_prefetches({"start", "end_date"})` | `[slot_pf]`, vẫn chỉ gọi `current_slots_prefetch` đúng 1 lần | Đúng như kết quả mong đợi | Pass |
