"""V2-235 (check_postgres_version_deploy) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `app_configs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-235 (check_postgres_version_deploy) — Bộ test Phân hoạch
import pytest

from pretalx.common import checks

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
