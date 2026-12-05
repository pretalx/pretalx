# U187 (validate_key) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.css import validate_key


pytestmark = pytest.mark.unit


def test_validate_key_allows_acceptable_css_property():
    assert validate_key(key="color", style={"color": "red"}) is None


@pytest.mark.parametrize(
    ("key", "value"),
    (
        ("border-top", "1px solid black"),
        ("margin-left", "auto"),
        ("padding-right", "10px"),
        ("background-color", "#ffffff"),
    ),
)
def test_validate_key_allows_valid_prefixed_property_values(key, value):
    assert validate_key(key=key, style={key: value}) is None


def test_validate_key_rejects_disallowed_attribute_in_prefixed_property():
    with pytest.raises(ValidationError) as exc_info:
        validate_key(key="border-radius", style={"border-radius": "expression(1)"})

    assert "expression(1)" in str(exc_info.value)
    assert "border-radius" in str(exc_info.value)


def test_validate_key_rejects_disallowed_css_property():
    with pytest.raises(ValidationError) as exc_info:
        validate_key(key="position", style={"position": "fixed"})

    assert "position" in str(exc_info.value)
