# Bộ kiểm thử Hộp đen hợp nhất — V2-079 (`validate_key`)

- **File nguồn:** `src/pretalx/common/text/css.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_079_validate_key.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `từng giá trị trong style[key] (tách bởi ' ')` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số chữ số trước đơn vị (regex \d{0,2}\.?\d{0,2}): 4 chữ số (9999px) hợp lệ, 5 chữ số (10000px) không hợp lệ.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `key`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `key` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: ∈ acceptable_css_properties → hợp lệ; P2: tiền tố background/border/margin/padding → kiểm tra giá trị | P3: thuộc tính khác → ValidationError | Không có biên số – chỉ phân hoạch |
| `từng giá trị trong style[key] (tách bởi ' ')` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: ∈ acceptable_css_keywords; P2: khớp valid_css_values (#hex thường, rgb(), số+đơn vị, tối đa 4 chữ số) | P3: không khớp → ValidationError | số chữ số trước đơn vị (regex \d{0,2}\.?\d{0,2}): 4 chữ số (9999px) hợp lệ, 5 chữ số (10000px) không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U187-BB-01` | Phân hoạch | key: P1 | style={'color':'red'} | validate_key(key='color', style=style) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-02` | Phân hoạch | key: P2; từng giá trị trong style[key] (tách bởi ' '): P1 | style={'margin-top':'auto'} | validate_key(key='margin-top', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-03` | Phân hoạch | key: P2; từng giá trị trong style[key] (tách bởi ' '): P2 | style={'background':'#ff0000'} | validate_key(key='background', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-04` | Phân hoạch | từng giá trị trong style[key] (tách bởi ' '): P3 | style={'border':'url(x)'} | validate_key(key='border', style=style) | ValidationError '“url(x)” is not allowed as attribute of “border”' | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-05` | Phân hoạch | từng giá trị trong style[key] (tách bởi ' '): P3 (hex hoa) | style={'background':'#FF0000'} | validate_key(key='background', style=style) | Mong đợi hợp lệ như #ff0000; thực tế ValidationError do regex chỉ [0-9a-f] [NGHI LỖI: không phân biệt hoa thường cho mã màu] | XFAIL (NGHI LỖI: regex mã màu chỉ nhận [0-9a-f], không nhận chữ hoa) | **XFAIL** |
| `U187-BB-06` | Phân hoạch | key: P3 | style={'position':'fixed'} | validate_key(key='position', style=style) | ValidationError 'You are not allowed to include “position” keys in your CSS.' | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-07` | Biên | từng giá trị trong style[key] (tách bởi ' '): 4 chữ số (max, P2) | style={'padding':'9999px'} | validate_key(key='padding', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-08` | Cận biên | từng giá trị trong style[key] (tách bởi ' '): 5 chữ số (max+1, P3) | style={'padding':'10000px'} | validate_key(key='padding', style=style) | ValidationError '“10000px” is not allowed as attribute of “padding”' | Đúng như kết quả mong đợi | **Pass** |
