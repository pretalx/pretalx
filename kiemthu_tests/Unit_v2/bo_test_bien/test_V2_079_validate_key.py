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
