# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-294` (`validate_event_slug_permitted`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_294_validate_event_slug_permitted.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã sự kiện (value) | Độ dài chuỗi (bước nhảy 1 ký tự) | 9 ký tự ("pycon2026") | 0 (chuỗi rỗng "", không thể < 0), 1 (độ dài ngắn nhất bị cấm "p" và hợp lệ "a"), 2 (cận biên trên "pp") |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã sự kiện (value) | P1: Chuỗi sau khi chuyển chữ thường không nằm trong 19 mã bị cấm (ví dụ 'pycon2026', 'api-v2') | P2: Chuỗi chữ thường nằm trong 19 mã bị cấm (ví dụ 'orga', '404'); P3: Chuỗi chữ hoa hoặc hỗn hợp khớp mã bị cấm sau khi chuyển chữ thường (ví dụ 'ORGA', 'API') |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-294-BB-01` | Phân hoạch | value: P1 | không có | validate_event_slug_permitted('pycon2026') | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-02` | Phân hoạch | value: P2 | không có | validate_event_slug_permitted('orga') | Ném ValidationError với code='invalid', params={'value': 'orga'}, thông báo chứa 'orga' | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-03` | Phân hoạch | value: P3 | không có | validate_event_slug_permitted('API') | Ném ValidationError với code='invalid', params={'value': 'API'}, thông báo chứa 'API' | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-04` | Biên | len(value) = 0 ('', không thể < 0) | không có | validate_event_slug_permitted('') | Trả về None (không nằm trong danh sách cấm) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-05` | Biên | len(value) = 1 ('p', mã ngắn nhất bị cấm) | không có | validate_event_slug_permitted('p') | Ném ValidationError (code='invalid', params={'value': 'p'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-06` | Cận biên | len(value) = 1 ('a', không bị cấm) | không có | validate_event_slug_permitted('a') | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-07` | Cận biên | len(value) = 2 ('pp', dài hơn 'p' 1 ký tự) | không có | validate_event_slug_permitted('pp') | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_294_validate_event_slug_permitted.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_294_validate_event_slug_permitted.py
"""V2-294 (validate_event_slug_permitted) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.event.models.event import validate_event_slug_permitted

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_294_BB_01_permitted_slug():
    """V2-294-BB-01: slug không nằm trong danh sách cấm -> trả về None."""
    assert validate_event_slug_permitted("pycon2026") is None

def test_V2_294_BB_02_forbidden_slug_lowercase():
    """V2-294-BB-02: slug chữ thường nằm trong danh sách cấm -> ValidationError."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("orga")

    err = exc_info.value
    assert err.code == "invalid"
    assert err.params == {"value": "orga"}
    assert "orga" in str(err)

def test_V2_294_BB_03_forbidden_slug_uppercase():
    """V2-294-BB-03: slug chữ hoa trùng danh sách cấm sau .lower() -> ValidationError."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("API")

    err = exc_info.value
    assert err.code == "invalid"
    assert err.params == {"value": "API"}
    assert "API" in str(err)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_294_BB_04_boundary_empty_string():
    """V2-294-BB-04 (Biên): độ dài 0 ('') -> không bị cấm."""
    assert validate_event_slug_permitted("") is None

def test_V2_294_BB_05_boundary_len1_forbidden_p():
    """V2-294-BB-05 (Biên): độ dài 1 ('p') -> ValidationError."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("p")
    assert exc_info.value.code == "invalid"
    assert exc_info.value.params == {"value": "p"}

def test_V2_294_BB_06_near_boundary_len1_permitted():
    """V2-294-BB-06 (Cận biên): độ dài 1 ('a') -> hợp lệ."""
    assert validate_event_slug_permitted("a") is None

def test_V2_294_BB_07_near_boundary_len2_permitted():
    """V2-294-BB-07 (Cận biên): độ dài 2 ('pp') -> hợp lệ."""
    assert validate_event_slug_permitted("pp") is None
```
