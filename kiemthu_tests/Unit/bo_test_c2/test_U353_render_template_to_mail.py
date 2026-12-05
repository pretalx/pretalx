# U353 (render_template_to_mail) — Bộ test Hộp trắng (C2)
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


def test_render_template_to_mail_rejects_unsaved_template():
    template = SimpleNamespace(_state=SimpleNamespace(adding=True))

    with pytest.raises(ValueError, match="requires a saved MailTemplate"):
        render_template_to_mail(template)


def test_render_template_to_mail_delegates_and_copies_envelope(monkeypatch):
    template = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        subject="Subj",
        text="Body",
        event=SimpleNamespace(pk=1),
        reply_to="reply@example.com",
        bcc="bcc@example.com",
    )
    fake_mail = SimpleNamespace(template=None, reply_to=None, bcc=None)
    captured = {}

    def fake_render_to_mail(**kwargs):
        captured.update(kwargs)
        return fake_mail

    monkeypatch.setattr(mail_render, "render_to_mail", fake_render_to_mail)

    result = render_template_to_mail(
        template,
        locale="de",
        safe_extra_context={"a": 1},
        context_kwargs={"user": "u"},
    )

    assert result is fake_mail
    assert captured == {
        "subject_template": "Subj",
        "text_template": "Body",
        "event": template.event,
        "locale": "de",
        "safe_extra_context": {"a": 1},
        "context_kwargs": {"user": "u"},
    }
    assert fake_mail.template is template
    assert fake_mail.reply_to == "reply@example.com"
    assert fake_mail.bcc == "bcc@example.com"
