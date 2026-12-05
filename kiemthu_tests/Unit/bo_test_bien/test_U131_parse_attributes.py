# U131 (parse_attributes) — Bộ test Biên
from types import SimpleNamespace
import pytest
from django.template.base import TemplateSyntaxError
from pretalx.common.components import parse_attributes


@pytest.mark.parametrize('bits, props, slots, expected_keys', [(['button'], {'label', 'color'}, (), {})], ids=['U131-BB-07'])
def test_parse_attributes_valid(mocker, bits, props, slots, expected_keys):
    parser = mocker.MagicMock()
    parser.compile_filter.side_effect = lambda v: f"compiled:{v}"
    token = SimpleNamespace(split_contents=lambda: bits)
    result = parse_attributes(parser, token, props, slots)
    assert result == {k: f"compiled:{v}" for k, v in expected_keys.items()}
    assert parser.compile_filter.call_count == len(expected_keys)
