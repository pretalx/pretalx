# U187 · `validate_key` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/css.py` (dòng 112–130)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U187_validate_key.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `từng giá trị trong style[key] (tách bởi ' ')`, `key`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`từng giá trị trong style[key] (tách bởi ' ')`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| key | P1: ∈ acceptable_css_properties → hợp lệ; P2: tiền tố background/border/margin/padding → kiểm tra giá trị | P3: thuộc tính khác → ValidationError | không có biên số – chỉ phân hoạch |
| từng giá trị trong style[key] (tách bởi ' ') | P1: ∈ acceptable_css_keywords; P2: khớp valid_css_values (#hex thường, rgb(), số+đơn vị, tối đa 4 chữ số) | P3: không khớp → ValidationError | số chữ số trước đơn vị (regex \d{0,2}\.?\d{0,2}): 4 chữ số (9999px) hợp lệ, 5 chữ số (10000px) không hợp lệ |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U187-BB-01 | key: P1 | style={'color':'red'} | validate_key(key='color', style=style) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| U187-BB-02 | key: P2; từng giá trị trong style[key] (tách bởi ' '): P1 | style={'margin-top':'auto'} | validate_key(key='margin-top', style=style) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U187-BB-03 | key: P2; từng giá trị trong style[key] (tách bởi ' '): P2 | style={'background':'#ff0000'} | validate_key(key='background', style=style) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U187-BB-04 | từng giá trị trong style[key] (tách bởi ' '): P3 | style={'border':'url(x)'} | validate_key(key='border', style=style) | ValidationError '“url(x)” is not allowed as attribute of “border”' | Đúng như kết quả mong đợi | Pass |
| U187-BB-05 | từng giá trị trong style[key] (tách bởi ' '): P3 (hex hoa) | style={'background':'#FF0000'} | validate_key(key='background', style=style) | Mong đợi hợp lệ như #ff0000; thực tế ValidationError do regex chỉ [0-9a-f] [NGHI LỖI: không phân biệt hoa thường cho mã màu] | XFAIL (NGHI LỖI: regex mã màu chỉ nhận [0-9a-f], không nhận chữ hoa) | XFAIL |
| U187-BB-06 | key: P3 | style={'position':'fixed'} | validate_key(key='position', style=style) | ValidationError 'You are not allowed to include “position” keys in your CSS.' | Đúng như kết quả mong đợi | Pass |
