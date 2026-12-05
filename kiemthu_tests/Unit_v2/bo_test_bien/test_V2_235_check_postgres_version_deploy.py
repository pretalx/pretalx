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
