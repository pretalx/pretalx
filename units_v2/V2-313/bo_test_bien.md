# V2-313 · `OutboxMailTable.value_to_recipients` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_313_OutboxMailTable_value_to_recipients.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``record.to_speakers.all()``, ``record.to``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``record.to_speakers.all()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng speaker: 0 (biên rỗng), 1 (cận biên), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| ``record.to`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `len(record.to)`: 0 (`""`), 1 (`"a"`) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-313-BB-05 | Biên | `len(to_speakers) = 0`, `len(record.to) = 0` (`""`) | `to_speakers=[]`, `record.to=""` | `value_to_recipients(record)` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-06 | Cận biên | `len(to_speakers) = 1`, `len(record.to) = 0` (`""`) | `to_speakers=[Alice]`, `record.to=""` | `value_to_recipients(record)` | Trả về `["Alice"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-07 | Cận biên | `len(to_speakers) = 0`, `len(record.to) = 1` (`"a"`) | `to_speakers=[]`, `record.to="a"` | `value_to_recipients(record)` | Trả về `["a"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-08 | Cận biên | `len(to_speakers) = 2`, `len(record.to) = 1` (`"a"`) | `to_speakers=[Alice, Bob]`, `record.to="a"` | `value_to_recipients(record)` | Trả về `["Alice", "Bob", "a"]` | Đúng như kết quả mong đợi | Pass |
