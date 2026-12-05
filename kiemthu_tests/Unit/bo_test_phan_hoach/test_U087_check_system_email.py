# U087 (check_system_email) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from django.test import override_settings
from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


@pytest.mark.parametrize('app_configs, mailers, mail_from, expected', [(None, {'default': {'OPTIONS': _VALID_OPTS}}, 'orga@example.org', []), (None, {}, 'Pretalx <orga@example.org>', []), ([SimpleNamespace()], {'default': {'OPTIONS': {'host': ''}}}, '', []), (None, {'default': {'OPTIONS': {**_VALID_OPTS, 'host': ''}}}, 'orga@example.org', [(WARNING, 'pretalx.W003', 'Missing email configuration: mail.host', '#the-mail-section')]), (None, {'default': {'OPTIONS': {**_VALID_OPTS, 'port': None}}}, 'orga@example.org', [(WARNING, 'pretalx.W003', 'Missing email configuration: mail.port', None)]), (None, {'default': {'OPTIONS': _VALID_OPTS}}, '', [(WARNING, 'pretalx.W003', 'Missing email configuration: mail.from', None)]), (None, {'default': {'OPTIONS': _VALID_OPTS}}, 'pretalx', [(ERROR, 'pretalx.E003', 'MAIL_FROM is set but does not contain a valid email address.', None)]), (None, {'default': {'OPTIONS': {**_VALID_OPTS, 'use_tls': True, 'use_ssl': True}}}, 'orga@example.org', [(ERROR, 'pretalx.E002', 'Both mail.tls and mail.ssl are set, but only one of the two may be set.', None)])], ids=['U087-BB-01', 'U087-BB-02', 'U087-BB-03', 'U087-BB-04', 'U087-BB-05', 'U087-BB-06', 'U087-BB-07', 'U087-BB-08'])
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
