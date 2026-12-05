# U078 (resolve_envelope) — Bộ test Hộp trắng (C2)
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
