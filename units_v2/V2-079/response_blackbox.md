# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-079` (`validate_key`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/text/css.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_079_validate_key.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số chữ số của giá trị kích thước trong `style[key]` | Số nguyên (bước nhảy 1) | 2 chữ số (10px) | 3 chữ số (999px), 4 chữ số (9999px - tối đa hợp lệ), 5 chữ số (10000px - không hợp lệ) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên thuộc tính CSS (`key`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên thuộc tính CSS (`key`) | P1: ∈ `acceptable_css_properties` → hợp lệ; P2: họ `background` hoặc `border` hoặc `margin` hoặc `padding` → kiểm tra giá trị | P3: thuộc tính khác → `ValidationError` |
| Giá trị thuộc tính (`style[key]`) | P1: ∈ `acceptable_css_keywords`; P2: khớp `valid_css_values` (#hex thường, `rgb()`, số kèm đơn vị, tối đa 4 chữ số) | P3: không khớp → `ValidationError` |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-079-BB-01` | Phân hoạch | key: P1 | style={'color':'red'} | validate_key(key='color', style=style) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-02` | Phân hoạch | key: P2; giá trị style[key]: P1 | style={'margin-top':'auto'} | validate_key(key='margin-top', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-03` | Phân hoạch | key: P2; giá trị style[key]: P2 | style={'background':'#ff0000'} | validate_key(key='background', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-04` | Phân hoạch | giá trị style[key]: P3 | style={'border':'url(x)'} | validate_key(key='border', style=style) | ValidationError '“url(x)” is not allowed as attribute of “border”' | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-05` | Phân hoạch | giá trị style[key]: P3 (hex hoa) | style={'background':'#FF0000'} | validate_key(key='background', style=style) | Mong đợi hợp lệ như #ff0000; thực tế ValidationError do regex chỉ [0-9a-f] [NGHI LỖI: không phân biệt hoa thường cho mã màu] | Fail (NGHI LỖI: regex mã màu chỉ nhận [0-9a-f], không nhận chữ hoa) | **Fail** |
| `V2-079-BB-06` | Phân hoạch | key: P3 | style={'position':'fixed'} | validate_key(key='position', style=style) | ValidationError 'You are not allowed to include “position” keys in your CSS.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-07` | Biên | số chữ số giá trị style[key]: 4 chữ số (max, P2) | style={'padding':'9999px'} | validate_key(key='padding', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-08` | Cận biên | số chữ số giá trị style[key]: 5 chữ số (max+1, P3) | style={'padding':'10000px'} | validate_key(key='padding', style=style) | ValidationError '“10000px” is not allowed as attribute of “padding”' | Đúng như kết quả mong đợi | **Pass** |
| `V2-079-BB-09` | Cận biên | số chữ số giá trị style[key]: 3 chữ số (max-1, P2) | style={'padding':'999px'} | validate_key(key='padding', style=style) | Trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_079_validate_key.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_079_validate_key.py
"""V2-079 (validate_key) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): từng giá trị trong style[key] (tách bởi ' ')
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): key
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.css import validate_key

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.parametrize('key, value', [('color', 'red'), ('margin-top', 'auto'), ('background', '#ff0000')], ids=['V2-079-BB-01', 'V2-079-BB-02', 'V2-079-BB-03'])
def test_validate_key_valid(key, value):
    assert validate_key(key=key, style={key: value}) is None

@pytest.mark.parametrize('key, value, message', [('border', 'url(x)', '“url(x)” is not allowed as attribute of “border”'), ('position', 'fixed', 'You are not allowed to include “position” keys in your CSS.')], ids=['V2-079-BB-04', 'V2-079-BB-06'])
def test_validate_key_invalid(key, value, message):
    with pytest.raises(ValidationError) as exc:
        validate_key(key=key, style={key: value})
    assert exc.value.messages == [message]

# NGHI LỖI: regex mã màu chỉ nhận [0-9a-f], không nhận chữ hoa
def test_V2_079_BB_05():
    assert validate_key(key="background", style={"background": "#FF0000"}) is None

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('key, value', [('padding', '9999px'), ('padding', '999px')], ids=['V2-079-BB-07', 'V2-079-BB-09'])
def test_validate_key_valid_bva(key, value):
    assert validate_key(key=key, style={key: value}) is None

@pytest.mark.parametrize('key, value, message', [('padding', '10000px', '“10000px” is not allowed as attribute of “padding”')], ids=['V2-079-BB-08'])
def test_validate_key_invalid_bva(key, value, message):
    with pytest.raises(ValidationError) as exc:
        validate_key(key=key, style={key: value})
    assert exc.value.messages == [message]
```
