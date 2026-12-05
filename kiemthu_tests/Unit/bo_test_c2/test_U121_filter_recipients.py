# U121 (filter_recipients) — Bộ test Hộp trắng (C2)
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
