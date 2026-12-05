# U187 · `validate_key` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/text/css.py` (dòng 112–130)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U187_validate_key.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `từng giá trị trong style[key] (tách bởi ' ')`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `key`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `từng giá trị trong style[key] (tách bởi ' ')` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số chữ số trước đơn vị (regex \d{0,2}\.?\d{0,2}): 4 chữ số (9999px) hợp lệ, 5 chữ số (10000px) không hợp lệ | Xét biên mạnh (OFAT) |
| `key` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U187-BB-07 | Biên | từng giá trị trong style[key] (tách bởi ' '): 4 chữ số (max, P2) | style={'padding':'9999px'} | validate_key(key='padding', style=style) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U187-BB-08 | Cận biên | từng giá trị trong style[key] (tách bởi ' '): 5 chữ số (max+1, P3) | style={'padding':'10000px'} | validate_key(key='padding', style=style) | ValidationError '“10000px” is not allowed as attribute of “padding”' | Đúng như kết quả mong đợi | Pass |
