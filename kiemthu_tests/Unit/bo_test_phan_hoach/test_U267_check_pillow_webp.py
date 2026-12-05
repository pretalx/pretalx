# U267 (check_pillow_webp) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from django.test import override_settings
from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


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
