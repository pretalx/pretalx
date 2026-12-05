"""V2-072 (parse_attributes) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: token.split_contents() (số bit thuộc tính) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U131 (parse_attributes) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.template.base import TemplateSyntaxError


from pretalx.common.components import parse_attributes


@pytest.mark.parametrize('bits, props, slots, expected_keys', [(['button'], {'label', 'color'}, (), {}), (['button', "label='Save'"], {'label', 'color'}, (), {'label': "'Save'"}), (['button', "label='Save'", "color='danger'"], {'label', 'color'}, (), {'label': "'Save'", 'color': "'danger'"})], ids=['U131-BB-07', 'U131-BB-08', 'U131-BB-09'])
def test_parse_attributes_valid(mocker, bits, props, slots, expected_keys):
    parser = mocker.MagicMock()
    parser.compile_filter.side_effect = lambda v: f"compiled:{v}"
    token = SimpleNamespace(split_contents=lambda: bits)
    result = parse_attributes(parser, token, props, slots)
    assert result == {k: f"compiled:{v}" for k, v in expected_keys.items()}
    assert parser.compile_filter.call_count == len(expected_keys)
