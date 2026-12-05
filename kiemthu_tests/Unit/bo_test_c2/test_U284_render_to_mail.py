# U284 (render_to_mail) — Bộ test Hộp trắng (C2)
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


def test_render_to_mail_renders_and_truncates_subject(monkeypatch):
    captured = {}

    def fake_get_mail_context(*, safe_extra_context=None, **kwargs):
        captured["safe_extra_context"] = safe_extra_context
        captured["kwargs"] = kwargs
        return {"name": "Ada"}

    monkeypatch.setattr(mail_render, "get_mail_context", fake_get_mail_context)
    monkeypatch.setattr(
        mail_render,
        "format_map",
        lambda tpl, ctx, mode: FormattedString(tpl.format(**ctx)),
    )
    monkeypatch.setattr(mail_render, "render_mail_body", lambda html: f"<p>{html}</p>")

    long_subject = "Hi {name} " + ("x" * 210)
    mail = render_to_mail(
        subject_template=long_subject,
        text_template="Body for {name}",
        event=None,
        locale="en",
        safe_extra_context={"k": 1},
        context_kwargs={"user": "u"},
    )

    assert captured["safe_extra_context"] == {"k": 1}
    assert captured["kwargs"] == {"user": "u", "event": None}
    assert len(mail.subject) == 199
    assert mail.subject.endswith("…")
    assert isinstance(mail.subject, FormattedString)
    assert mail.text == "Body for Ada"
    assert mail.text_html == "<p>Body for Ada</p>"
    assert mail.locale == "en"


def test_render_to_mail_wraps_key_error_as_send_mail_exception(monkeypatch):
    monkeypatch.setattr(mail_render, "get_mail_context", lambda **kwargs: {})

    def raising_format_map(tpl, ctx, mode):
        raise KeyError("missing_var")

    monkeypatch.setattr(mail_render, "format_map", raising_format_map)

    with pytest.raises(SendMailException, match="Experienced KeyError when rendering email text"):
        render_to_mail(subject_template="{missing_var}", text_template="body")
