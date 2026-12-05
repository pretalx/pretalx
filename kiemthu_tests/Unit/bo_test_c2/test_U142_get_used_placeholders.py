# U142 (get_used_placeholders) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain.placeholders import (
    BaseRichMailTextPlaceholder,
    TrustedPlainMailTextPlaceholder,
    get_used_placeholders,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "expected"),
    (
        (None, set()),
        ("", set()),
        ({}, set()),
        ("Hello {name}, welcome to {event}! Literal {}", {"name", "event"}),
        ("No placeholders here", set()),
        (SimpleNamespace(data={"en": "Hi {a}", "de": "Hallo {b}"}), {"a", "b"}),
        ({"en": "Hi {a}", "de": "{b} and {a}"}, {"a", "b"}),
        (12345, set()),
    ),
)
def test_get_used_placeholders(text, expected):
    assert get_used_placeholders(text) == expected
