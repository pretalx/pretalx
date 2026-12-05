"""V2-143 (check_admin_email) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: settings.ADMINS (số phần tử) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U266 (check_admin_email) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.core.checks import ERROR, INFO, WARNING


from django.test import override_settings


from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email


_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}


@pytest.mark.parametrize('app_configs, admins, expected_count, expected_id', [(None, [], 1, 'pretalx.I002'), (None, [('Admin', 'admin@example.org')], 0, None), ([], [('A', 'a@example.org'), ('B', 'b@example.org')], 0, None)], ids=['U266-BB-02', 'U266-BB-03', 'U266-BB-04'])
def test_check_admin_email(app_configs, admins, expected_count, expected_id):
    with override_settings(ADMINS=admins):
        result = check_admin_email(app_configs)
    assert len(result) == expected_count
    if expected_id:
        assert result[0].level == INFO
        assert result[0].id == expected_id
