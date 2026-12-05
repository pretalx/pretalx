# U087 (check_system_email) — Bộ test Biên
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from django.test import override_settings
from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


@pytest.mark.parametrize('app_configs, mailers, mail_from, expected', [(None, {'default': {'OPTIONS': {**_VALID_OPTS, 'port': 0}}}, 'orga@example.org', [(WARNING, 'pretalx.W003', 'Missing email configuration: mail.port', None)])], ids=['U087-BB-09'])
def test_check_system_email(app_configs, mailers, mail_from, expected):
    with override_settings(MAILERS=mailers, MAIL_FROM=mail_from):
        result = check_system_email(app_configs)
    assert len(result) == len(expected)
    for msg, (level, err_id, text, hint_suffix) in zip(result, expected):
        assert msg.level == level
        assert msg.id == err_id
        assert msg.msg == text
        if hint_suffix:
            assert msg.hint.endswith(hint_suffix)
