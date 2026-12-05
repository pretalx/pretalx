from types import SimpleNamespace

import pytest
from django.core.checks import ERROR, INFO, WARNING

from pretalx.common import checks

pytestmark = pytest.mark.unit


def test_check_admin_email_skips_when_app_configs_given(settings):
    settings.ADMINS = []

    assert checks.check_admin_email(app_configs=["pretalx.common"]) == []


def test_check_admin_email_warns_when_admins_empty(settings):
    settings.ADMINS = []

    messages = checks.check_admin_email(app_configs=None)

    assert len(messages) == 1
    assert messages[0].level == INFO
    assert messages[0].id == "pretalx.I002"


def test_check_admin_email_ok_when_admins_configured(settings):
    settings.ADMINS = [("Admin", "admin@example.com")]

    assert checks.check_admin_email(app_configs=None) == []


def test_check_system_email_skips_when_app_configs_given():
    assert checks.check_system_email(app_configs=["pretalx.common"]) == []


def test_check_system_email_missing_options_and_invalid_from(settings):
    settings.MAILERS = {}
    settings.MAIL_FROM = "not-an-email"

    messages = checks.check_system_email(app_configs=None)

    assert [m.id for m in messages] == ["pretalx.E003"]
    assert messages[0].level == ERROR


def test_check_system_email_missing_fields_and_both_tls_ssl(settings):
    settings.MAILERS = {
        "default": {
            "OPTIONS": {
                "host": "",
                "port": None,
                "use_tls": True,
                "use_ssl": True,
            }
        }
    }
    settings.MAIL_FROM = ""

    messages = checks.check_system_email(app_configs=None)

    assert [m.id for m in messages] == ["pretalx.W003", "pretalx.E002"]
    assert messages[0].level == WARNING
    assert "mail.host, mail.port, mail.from" in messages[0].msg
    assert messages[1].level == ERROR


def test_check_system_email_valid_configuration(settings):
    settings.MAILERS = {
        "default": {
            "OPTIONS": {
                "host": "smtp.example.com",
                "port": 587,
                "use_tls": True,
                "use_ssl": False,
            }
        }
    }
    settings.MAIL_FROM = "Pretalx <noreply@example.com>"

    assert checks.check_system_email(app_configs=None) == []


def test_check_pillow_webp_skips_when_app_configs_given():
    assert checks.check_pillow_webp(app_configs=["pretalx.common"]) == []


def test_check_pillow_webp_warns_when_webp_unsupported(monkeypatch):
    monkeypatch.setattr("PIL.features.check", lambda name: False)

    messages = checks.check_pillow_webp(app_configs=None)

    assert len(messages) == 1
    assert messages[0].level == WARNING
    assert messages[0].id == "pretalx.W005"


def test_check_pillow_webp_ok_when_webp_supported(monkeypatch):
    monkeypatch.setattr("PIL.features.check", lambda name: name == "webp")

    assert checks.check_pillow_webp(app_configs=None) == []
