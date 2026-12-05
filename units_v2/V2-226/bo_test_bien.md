# U182 · `RequestRequire.get_help_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/forms.py` (dòng 161–181)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U182_RequestRequire_get_help_text.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `min_length`, `max_length`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `text`, `count_in`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `min_length` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 | Xét biên mạnh (OFAT) |
| `max_length` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1, 2 | Xét biên mạnh (OFAT) |
| `text` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `count_in` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U182-BB-05 | Biên | min_length: P1; max_length: P1 (biên min=0, max=0) | - | get_help_text('', 0, 0) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U182-BB-06 | Cận biên | min_length: P2; max_length: P1 (cận biên min=1) | - | get_help_text('', 1, None, 'chars') | 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | Pass |
| U182-BB-07 | Cận biên | max_length: P2 (cận biên max=1) | - | get_help_text('', None, 1, 'chars') | 'Please write at most 1 characters.' | Đúng như kết quả mong đợi | Pass |
