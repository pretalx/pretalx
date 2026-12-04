from types import SimpleNamespace

import pytest

from pretalx.mail.domain.placeholders import (
    BaseRichMailTextPlaceholder,
    TrustedPlainMailTextPlaceholder,
    get_used_placeholders,
)

pytestmark = pytest.mark.unit


def test_trusted_plain_mail_text_placeholder_render():
    placeholder = TrustedPlainMailTextPlaceholder(
        identifier="greeting",
        args=("user", "event"),
        func=lambda user, event: f"{user.name} @ {event.name}",
        sample="Ada @ Conf",
    )

    result = placeholder.render(
        {
            "user": SimpleNamespace(name="Ada"),
            "event": SimpleNamespace(name="Conf"),
            "extra": "ignored",
        }
    )

    assert result == "Ada @ Conf"


@pytest.mark.parametrize(
    ("explanation", "expected"),
    (
        (None, ""),
        ("Speaker display name", "Speaker display name"),
    ),
)
def test_base_rich_mail_text_placeholder_explanation(explanation, expected):
    placeholder = BaseRichMailTextPlaceholder(
        identifier="rich",
        args=("submission",),
        sample="sample",
        explanation=explanation,
    )

    assert placeholder.explanation == expected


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
