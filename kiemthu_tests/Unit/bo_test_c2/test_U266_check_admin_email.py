# U266 (check_admin_email) — Bộ test Hộp trắng (C2)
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
