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
