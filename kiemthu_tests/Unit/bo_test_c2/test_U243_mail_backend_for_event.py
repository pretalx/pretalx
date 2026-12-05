# U243 (mail_backend_for_event) — Bộ test Hộp trắng (C2)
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
