# U354 (deliver_payload) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import smtp as mail_smtp
from pretalx.mail.domain.smtp import (
    deliver_payload,
    filter_recipients,
    mail_backend_for_event,
    resolve_envelope,
)


pytestmark = pytest.mark.unit

def _event(
    *,
    name="PyCon",
    email="orga@pycon.org",
    smtp_use_custom=False,
    smtp_host="smtp.custom.org",
    smtp_port=587,
    smtp_username="u",
    smtp_password="p",
    smtp_use_tls=True,
    smtp_use_ssl=False,
    mail_from="",
    reply_to="",
):
    return SimpleNamespace(
        name=name,
        email=email,
        mail_settings={
            "smtp_use_custom": smtp_use_custom,
            "smtp_host": smtp_host,
            "smtp_port": smtp_port,
            "smtp_username": smtp_username,
            "smtp_password": smtp_password,
            "smtp_use_tls": smtp_use_tls,
            "smtp_use_ssl": smtp_use_ssl,
            "mail_from": mail_from,
            "reply_to": reply_to,
        },
    )


def test_deliver_payload_noops_when_filtered_empty(monkeypatch, settings):
    settings.DEBUG = False
    settings.MAILERS = {"default": {"BACKEND": "django.core.mail.backends.smtp.EmailBackend"}}

    called = []
    monkeypatch.setattr(mail_smtp, "resolve_envelope", lambda *args: called.append(args))

    result = deliver_payload(
        event=None,
        to="ignored@example.org",
        subject="S",
        body="B",
        html="<p>B</p>",
    )

    assert result is None
    assert called == []


def test_deliver_payload_builds_and_sends_message(monkeypatch, settings):
    settings.DEBUG = True
    sent = []
    fake_backend = SimpleNamespace(send_messages=lambda msgs: sent.extend(msgs))
    monkeypatch.setattr(
        mail_smtp,
        "resolve_envelope",
        lambda event, reply_to: ("Sender <s@x.org>", ["r@x.org"], fake_backend),
    )
    monkeypatch.setattr(mail_smtp, "build_message", lambda **kwargs: kwargs)

    deliver_payload(
        event=SimpleNamespace(pk=1),
        to="user@example.org",
        subject="Hi",
        body="Body",
        html="<p>Body</p>",
        reply_to="r@x.org",
        cc=["cc@x.org"],
        bcc=["bcc@x.org"],
        attachments=[],
    )

    assert sent == [
        {
            "to": ["user@example.org"],
            "subject": "Hi",
            "body": "Body",
            "html": "<p>Body</p>",
            "reply_to": ["r@x.org"],
            "sender": "Sender <s@x.org>",
            "cc": ["cc@x.org"],
            "bcc": ["bcc@x.org"],
            "attachments": [],
        }
    ]
