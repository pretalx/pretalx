"""V2-143 (check_admin_email) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): settings.ADMINS (số phần tử)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): app_configs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from django.test import override_settings
from pretalx.common.checks import check_admin_email, check_pillow_webp, check_system_email

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_VALID_OPTS = {"host": "smtp.example.org", "port": 587, "use_tls": True, "use_ssl": False}

@pytest.mark.parametrize('app_configs, admins, expected_count, expected_id', [([SimpleNamespace()], [], 0, None)], ids=['V2-143-BB-01'])
def test_check_admin_email(app_configs, admins, expected_count, expected_id):
    with override_settings(ADMINS=admins):
        result = check_admin_email(app_configs)
    assert len(result) == expected_count
    if expected_id:
        assert result[0].level == INFO
        assert result[0].id == expected_id

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('app_configs, admins, expected_count, expected_id', [(None, [], 1, 'pretalx.I002'), (None, [('Admin', 'admin@example.org')], 0, None), ([], [('A', 'a@example.org'), ('B', 'b@example.org')], 0, None)], ids=['V2-143-BB-02', 'V2-143-BB-03', 'V2-143-BB-04'])
def test_check_admin_email_bva(app_configs, admins, expected_count, expected_id):
    with override_settings(ADMINS=admins):
        result = check_admin_email(app_configs)
    assert len(result) == expected_count
    if expected_id:
        assert result[0].level == INFO
        assert result[0].id == expected_id
