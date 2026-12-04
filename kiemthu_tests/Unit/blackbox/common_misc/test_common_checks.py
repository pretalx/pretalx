from types import SimpleNamespace

import pytest
from django.core.checks import ERROR, INFO, WARNING
from django.test import override_settings

from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


@pytest.mark.parametrize(
    "app_configs, admins, expected_count, expected_id",
    [
        ([SimpleNamespace()], [], 0, None),
        (None, [], 1, "pretalx.I002"),
        (None, [("Admin", "admin@example.org")], 0, None),
        ([], [("A", "a@example.org"), ("B", "b@example.org")], 0, None),
    ],
    ids=["U266-BB-01", "U266-BB-02", "U266-BB-03", "U266-BB-04"],
)
def test_check_admin_email(app_configs, admins, expected_count, expected_id):
    with override_settings(ADMINS=admins):
        result = check_admin_email(app_configs)
    assert len(result) == expected_count
    if expected_id:
        assert result[0].level == INFO
        assert result[0].id == expected_id


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


@pytest.mark.parametrize(
    "app_configs, mailers, mail_from, expected",
    [
        (None, {"default": {"OPTIONS": _VALID_OPTS}}, "orga@example.org", []),
        (None, {}, "Pretalx <orga@example.org>", []),
        ([SimpleNamespace()], {"default": {"OPTIONS": {"host": ""}}}, "", []),
        (
            None,
            {"default": {"OPTIONS": {**_VALID_OPTS, "host": ""}}},
            "orga@example.org",
            [(WARNING, "pretalx.W003", "Missing email configuration: mail.host", "#the-mail-section")],
        ),
        (
            None,
            {"default": {"OPTIONS": {**_VALID_OPTS, "port": None}}},
            "orga@example.org",
            [(WARNING, "pretalx.W003", "Missing email configuration: mail.port", None)],
        ),
        (
            None,
            {"default": {"OPTIONS": _VALID_OPTS}},
            "",
            [(WARNING, "pretalx.W003", "Missing email configuration: mail.from", None)],
        ),
        (
            None,
            {"default": {"OPTIONS": _VALID_OPTS}},
            "pretalx",
            [(ERROR, "pretalx.E003", "MAIL_FROM is set but does not contain a valid email address.", None)],
        ),
        (
            None,
            {"default": {"OPTIONS": {**_VALID_OPTS, "use_tls": True, "use_ssl": True}}},
            "orga@example.org",
            [(ERROR, "pretalx.E002", "Both mail.tls and mail.ssl are set, but only one of the two may be set.", None)],
        ),
        (
            None,
            {"default": {"OPTIONS": {**_VALID_OPTS, "port": 0}}},
            "orga@example.org",
            [(WARNING, "pretalx.W003", "Missing email configuration: mail.port", None)],
        ),
        (None, {"default": {"OPTIONS": {**_VALID_OPTS, "port": 1}}}, "orga@example.org", []),
    ],
    ids=[
        "U087-BB-01",
        "U087-BB-02",
        "U087-BB-03",
        "U087-BB-04",
        "U087-BB-05",
        "U087-BB-06",
        "U087-BB-07",
        "U087-BB-08",
        "U087-BB-09",
        "U087-BB-10",
    ],
)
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


@pytest.mark.parametrize(
    "app_configs, webp_ok, expect_called, expected_id",
    [
        (None, True, True, None),
        ([SimpleNamespace()], False, False, None),
        (None, False, True, "pretalx.W005"),
    ],
    ids=["U267-BB-01", "U267-BB-02", "U267-BB-03"],
)
def test_check_pillow_webp(mocker, app_configs, webp_ok, expect_called, expected_id):
    mock_check = mocker.patch("PIL.features.check", return_value=webp_ok)
    result = check_pillow_webp(app_configs)
    assert mock_check.called is expect_called
    if expected_id:
        assert len(result) == 1
        assert result[0].level == WARNING
        assert result[0].id == expected_id
        assert result[0].msg.startswith("Pillow is installed without WebP support")
    else:
        assert result == []
