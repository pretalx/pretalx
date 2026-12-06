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

@pytest.mark.parametrize('key, value', [('color', 'red'), ('margin-top', 'auto'), ('background', '#ff0000')], ids=['U187-BB-01', 'U187-BB-02', 'U187-BB-03'])
def test_validate_key_valid(key, value):
    assert validate_key(key=key, style={key: value}) is None

@pytest.mark.parametrize('key, value, message', [('border', 'url(x)', '“url(x)” is not allowed as attribute of “border”'), ('position', 'fixed', 'You are not allowed to include “position” keys in your CSS.')], ids=['U187-BB-04', 'U187-BB-06'])
def test_validate_key_invalid(key, value, message):
    with pytest.raises(ValidationError) as exc:
        validate_key(key=key, style={key: value})
    assert exc.value.messages == [message]

@pytest.mark.xfail(reason="NGHI LỖI: regex mã màu chỉ nhận [0-9a-f], không nhận chữ hoa", strict=True)
def test_U187_BB_05():
    assert validate_key(key="background", style={"background": "#FF0000"}) is None

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('key, value', [('padding', '9999px'), ('padding', '999px')], ids=['U187-BB-07', 'U187-BB-09'])
def test_validate_key_valid_bva(key, value):
    assert validate_key(key=key, style={key: value}) is None

@pytest.mark.parametrize('key, value, message', [('padding', '10000px', '“10000px” is not allowed as attribute of “padding”')], ids=['U187-BB-08'])
def test_validate_key_invalid_bva(key, value, message):
    with pytest.raises(ValidationError) as exc:
        validate_key(key=key, style={key: value})
    assert exc.value.messages == [message]
