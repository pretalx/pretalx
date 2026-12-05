# Kiểm thử Hộp đen hợp nhất — V2-079 (`validate_key`)

- **File nguồn:** `src/pretalx/common/text/css.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_079_validate_key.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Từng giá trị trong style[key] (tách bởi ' ') | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số chữ số trước đơn vị (regex \d{0,2}\.?\d{0,2}): 4 chữ số (9999px) hợp lệ, 5 chữ số (10000px) không hợp lệ |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Key.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Key | P1: ∈ acceptable_css_properties → hợp lệ; P2: tiền tố background/border/margin/padding → kiểm tra giá trị | P3: thuộc tính khác → ValidationError |
| Từng giá trị trong style[key] (tách bởi ' ') | P1: ∈ acceptable_css_keywords; P2: khớp valid_css_values (#hex thường, rgb(), số+đơn vị, tối đa 4 chữ số) | P3: không khớp → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U187-BB-01` | Phân hoạch | key: P1 | style={'color':'red'} | validate_key(key='color', style=style) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-02` | Phân hoạch | key: P2; từng giá trị trong style[key] (tách bởi ' '): P1 | style={'margin-top':'auto'} | validate_key(key='margin-top', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-03` | Phân hoạch | key: P2; từng giá trị trong style[key] (tách bởi ' '): P2 | style={'background':'#ff0000'} | validate_key(key='background', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-04` | Phân hoạch | từng giá trị trong style[key] (tách bởi ' '): P3 | style={'border':'url(x)'} | validate_key(key='border', style=style) | ValidationError '“url(x)” is not allowed as attribute of “border”' | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-05` | Phân hoạch | từng giá trị trong style[key] (tách bởi ' '): P3 (hex hoa) | style={'background':'#FF0000'} | validate_key(key='background', style=style) | Mong đợi hợp lệ như #ff0000; thực tế ValidationError do regex chỉ [0-9a-f] [NGHI LỖI: không phân biệt hoa thường cho mã màu] | XFAIL (NGHI LỖI: regex mã màu chỉ nhận [0-9a-f], không nhận chữ hoa) | **XFAIL** |
| `U187-BB-06` | Phân hoạch | key: P3 | style={'position':'fixed'} | validate_key(key='position', style=style) | ValidationError 'You are not allowed to include “position” keys in your CSS.' | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-07` | Biên | từng giá trị trong style[key] (tách bởi ' '): 4 chữ số (max, P2) | style={'padding':'9999px'} | validate_key(key='padding', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `U187-BB-08` | Cận biên | từng giá trị trong style[key] (tách bởi ' '): 5 chữ số (max+1, P3) | style={'padding':'10000px'} | validate_key(key='padding', style=style) | ValidationError '“10000px” is not allowed as attribute of “padding”' | Đúng như kết quả mong đợi | **Pass** |
