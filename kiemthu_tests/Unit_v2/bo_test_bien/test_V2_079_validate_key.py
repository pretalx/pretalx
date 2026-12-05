"""V2-079 (validate_key) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: từng giá trị trong style[key] (tách bởi ' ') (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U187 (validate_key) — Bộ test Biên & Cận biên


import pytest


from django.core.exceptions import ValidationError


from pretalx.common.text.css import validate_key


@pytest.mark.parametrize('key, value', [('padding', '9999px')], ids=['U187-BB-07'])
def test_validate_key_valid(key, value):
    assert validate_key(key=key, style={key: value}) is None


@pytest.mark.parametrize('key, value, message', [('padding', '10000px', '“10000px” is not allowed as attribute of “padding”')], ids=['U187-BB-08'])
def test_validate_key_invalid(key, value, message):
    with pytest.raises(ValidationError) as exc:
        validate_key(key=key, style={key: value})
    assert exc.value.messages == [message]
