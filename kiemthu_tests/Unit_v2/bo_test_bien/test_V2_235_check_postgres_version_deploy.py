"""V2-235 (check_postgres_version_deploy) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `app_configs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-235 (check_postgres_version_deploy) — Bộ test Biên & Cận biên (BVA)
import pytest

from pretalx.common import checks

pytestmark = pytest.mark.unit


def test_V2_235_BVA_01_boundary_zero_app_configs(monkeypatch):
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: ["W007"])
    assert checks.check_postgres_version_deploy([]) == ["W007"]


def test_V2_235_BVA_02_near_boundary_one_app_config(monkeypatch):
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: ["W007"])
    assert checks.check_postgres_version_deploy(["cfg1"]) == []
