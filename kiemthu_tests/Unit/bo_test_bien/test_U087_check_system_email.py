# U087 (check_system_email) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.core.checks import ERROR, INFO, WARNING


from django.test import override_settings


from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


@pytest.mark.parametrize('app_configs, mailers, mail_from, expected', [(None, {'default': {'OPTIONS': {**_VALID_OPTS, 'port': 0}}}, 'orga@example.org', [(WARNING, 'pretalx.W003', 'Missing email configuration: mail.port', None)]), (None, {'default': {'OPTIONS': {**_VALID_OPTS, 'port': 1}}}, 'orga@example.org', [])], ids=['U087-BB-09', 'U087-BB-10'])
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


@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra miền cổng 1..65535", strict=True)
def test_U087_BB_11():
    for port in (-1, 65536):
        with override_settings(
            MAILERS={"default": {"OPTIONS": {**_VALID_OPTS, "port": port}}},
            MAIL_FROM="orga@example.org",
        ):
            assert len(check_system_email(None)) == 1
