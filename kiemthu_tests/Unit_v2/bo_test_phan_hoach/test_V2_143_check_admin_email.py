"""V2-143 (check_admin_email) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: settings.ADMINS (số phần tử), app_configs (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U266 (check_admin_email) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from django.test import override_settings
from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


@pytest.mark.parametrize('app_configs, admins, expected_count, expected_id', [([SimpleNamespace()], [], 0, None)], ids=['U266-BB-01'])
def test_check_admin_email(app_configs, admins, expected_count, expected_id):
    with override_settings(ADMINS=admins):
        result = check_admin_email(app_configs)
    assert len(result) == expected_count
    if expected_id:
        assert result[0].level == INFO
        assert result[0].id == expected_id
