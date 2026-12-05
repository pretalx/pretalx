"""V2-079 (validate_key) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: từng giá trị trong style[key] (tách bởi ' '), key (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U187 (validate_key) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.css import validate_key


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
