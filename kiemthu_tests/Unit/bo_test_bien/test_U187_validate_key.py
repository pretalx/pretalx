# U187 (validate_key) — Bộ test Biên
import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.css import validate_key


@pytest.mark.parametrize('key, value', [('padding', '9999px')], ids=['U187-BB-07'])
def test_validate_key_valid(key, value):
    assert validate_key(key=key, style={key: value}) is None
