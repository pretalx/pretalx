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


@pytest.mark.parametrize(
    ("smtp_use_custom", "force_custom", "expected_timeout"),
    (
        (True, False, 600),
        (False, True, 10),
    ),
)
def test_mail_backend_for_event_returns_custom_backend(
    monkeypatch, smtp_use_custom, force_custom, expected_timeout
):
    captured = {}

    def fake_custom_backend(**kwargs):
        captured.update(kwargs)
        return "custom-backend"

    monkeypatch.setattr(mail_smtp, "CustomSMTPBackend", fake_custom_backend)
    event = _event(smtp_use_custom=smtp_use_custom)

    result = mail_backend_for_event(event, force_custom=force_custom)

    assert result == "custom-backend"
    assert captured["timeout"] == expected_timeout
    assert captured["host"] == "smtp.custom.org"


def test_mail_backend_for_event_returns_default_mailer(monkeypatch):
    monkeypatch.setattr(mail_smtp, "mailers", SimpleNamespace(default="default-backend"))
    event = _event(smtp_use_custom=False)

    assert mail_backend_for_event(event) == "default-backend"


def test_filter_recipients_handles_str_empties_and_debug_modes(settings):
    settings.DEBUG = True
    assert filter_recipients("a@example.org") == ["a@example.org"]

    settings.DEBUG = False
    settings.MAILERS = {"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}
    assert filter_recipients(["", "a@localhost", "b@real.org"]) == [
        "a@localhost",
        "b@real.org",
    ]

    settings.MAILERS = {"default": {"BACKEND": "django.core.mail.backends.smtp.EmailBackend"}}
    assert filter_recipients(["", "a@localhost", "b@example.com", "c@real.org"]) == [
        "c@real.org"
    ]


def test_resolve_envelope_without_event(monkeypatch, settings):
    settings.MAIL_FROM = "noreply@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mailers", SimpleNamespace(default="default-backend"))

    sender, reply_to, backend = resolve_envelope(None, "a@x.org,,b@x.org")

    assert sender == "pretalx <noreply@pretalx.org>"
    assert reply_to == ["a@x.org", "b@x.org"]
    assert backend == "default-backend"


def test_resolve_envelope_with_event_custom_smtp_and_reply_to_list(monkeypatch, settings):
    settings.MAIL_FROM = "global@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mail_backend_for_event", lambda event: "custom-backend")
    event = _event(smtp_use_custom=True, mail_from="custom@pycon.org")

    sender, reply_to, backend = resolve_envelope(event, ["r1@pycon.org", ""])

    assert sender == "PyCon <custom@pycon.org>"
    assert reply_to == ["r1@pycon.org"]
    assert backend == "custom-backend"


def test_resolve_envelope_with_event_falls_back_to_event_email_and_formats_str(
    monkeypatch, settings
):
    settings.MAIL_FROM = "global@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mail_backend_for_event", lambda event: "default-backend")
    event = _event(smtp_use_custom=False, reply_to="")

    sender, reply_to, backend = resolve_envelope(event, None)

    assert sender == "PyCon <global@pretalx.org>"
    assert reply_to == ["PyCon <orga@pycon.org>"]
    assert backend == "default-backend"


def test_resolve_envelope_with_custom_smtp_empty_mail_from_and_event_reply_to(
    monkeypatch, settings
):
    settings.MAIL_FROM = "global@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mail_backend_for_event", lambda event: "custom-backend")
    event = _event(smtp_use_custom=True, mail_from="", reply_to="team@pycon.org")

    sender, reply_to, _ = resolve_envelope(event, "")

    assert sender == "PyCon <global@pretalx.org>"
    assert reply_to == ["PyCon <team@pycon.org>"]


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
