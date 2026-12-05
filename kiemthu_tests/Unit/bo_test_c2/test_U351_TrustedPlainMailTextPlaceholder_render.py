# U351 (TrustedPlainMailTextPlaceholder.render) — Bộ test Hộp trắng (C2)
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
