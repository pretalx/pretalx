# U352 (BaseRichMailTextPlaceholder.explanation) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain.placeholders import (
    BaseRichMailTextPlaceholder,
    TrustedPlainMailTextPlaceholder,
    get_used_placeholders,
)


pytestmark = pytest.mark.unit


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
