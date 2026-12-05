# U087 (check_system_email) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from pretalx.common import checks


pytestmark = pytest.mark.unit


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
