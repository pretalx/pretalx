# U189 (assert_rendered) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.utils.safestring import mark_safe
from pretalx.common.exceptions import SendMailException
from pretalx.common.text.formatting import FormattedString
from pretalx.mail.domain import render as mail_render
from pretalx.mail.domain.render import (
    assert_rendered,
    render_template_to_mail,
    render_to_mail,
)


pytestmark = pytest.mark.unit


def test_assert_rendered_accepts_valid_types_and_none_html():
    assert_rendered(FormattedString("subj"), mark_safe("body"), None)
    assert_rendered(mark_safe("subj"), FormattedString("body"), FormattedString("<p>hi</p>"))


@pytest.mark.parametrize(
    ("subject", "text", "text_html", "expected_msg"),
    (
        ("plain", mark_safe("body"), None, "Mail subject must be a FormattedString or SafeString."),
        (mark_safe("subj"), "plain", None, "Mail text must be a FormattedString or SafeString."),
        (
            mark_safe("subj"),
            mark_safe("body"),
            "plain",
            "Mail text_html must be a FormattedString or SafeString or None.",
        ),
    ),
)
def test_assert_rendered_rejects_unrendered_strings(subject, text, text_html, expected_msg):
    with pytest.raises(TypeError, match=expected_msg):
        assert_rendered(subject, text, text_html)
