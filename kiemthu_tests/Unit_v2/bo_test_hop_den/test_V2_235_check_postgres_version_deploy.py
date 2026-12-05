"""V2-235 (check_postgres_version_deploy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): app_configs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from pretalx.common import checks

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_235_BB_01_none_app_configs_runs_check(monkeypatch):
    sentinel = ["pretalx.W007"]
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: sentinel)
    assert checks.check_postgres_version_deploy(None) is sentinel

def test_V2_235_BB_02_empty_list_app_configs_runs_check(monkeypatch):
    sentinel = ["pretalx.W007"]
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: sentinel)
    assert checks.check_postgres_version_deploy([]) is sentinel

def test_V2_235_BB_03_non_empty_app_configs_skips_check(monkeypatch):
    called = False

    def fake_msgs():
        nonlocal called
        called = True
        return ["pretalx.W007"]

    monkeypatch.setattr(checks, "_postgres_version_messages", fake_msgs)
    assert checks.check_postgres_version_deploy(["app1", "app2"]) == []
    assert called is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_235_BVA_01_boundary_zero_app_configs(monkeypatch):
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: ["W007"])
    assert checks.check_postgres_version_deploy([]) == ["W007"]

def test_V2_235_BVA_02_near_boundary_one_app_config(monkeypatch):
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: ["W007"])
    assert checks.check_postgres_version_deploy(["cfg1"]) == []
