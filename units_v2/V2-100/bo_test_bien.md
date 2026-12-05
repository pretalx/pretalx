# U147 · `get_option_count_help_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 11–28)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U147_get_option_count_help_text.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `min_number`, `max_number`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `text`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `min_number` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 | Xét biên mạnh (OFAT) |
| `max_number` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | max so với min: min-1, =min, min+1 | Xét biên mạnh (OFAT) |
| `text` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U147-BB-05 | Biên | max_number: =min (P2) | - | text='', min=2, max=2 | 'Please select exactly 2 options.' | Đúng như kết quả mong đợi | Pass |
| U147-BB-06 | Cận biên | max_number: min+1 (P2) | - | text='Pick', min=2, max=3 | 'Pick Please select between 2 and 3 options.' | Đúng như kết quả mong đợi | Pass |
| U147-BB-07 | Cận biên | max_number: min-1 (P2) | - | text='', min=3, max=2 | 'Please select between 3 and 2 options.' [NGHI LỖI: không kiểm tra min>max] | XFAIL (NGHI LỖI: không kiểm tra min>max) | XFAIL |
