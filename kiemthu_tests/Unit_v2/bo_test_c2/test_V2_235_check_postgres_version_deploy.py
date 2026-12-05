# V2-235 (check_postgres_version_deploy) — Bộ test Hộp trắng (C2)
import pytest

from pretalx.common import checks

pytestmark = pytest.mark.unit


def test_V2_235_C2_branch_L220_true_app_configs_truthy(monkeypatch):
    """Nhánh L220→L221 (Đúng): app_configs truthy -> trả về []."""
    called = []
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: called.append(1) or ["W"])
    assert checks.check_postgres_version_deploy([object()]) == []
    assert called == []


def test_V2_235_C2_branch_L220_false_app_configs_falsy(monkeypatch):
    """Nhánh L220→L222 (Sai): app_configs falsy -> gọi _postgres_version_messages()."""
    expected = ["W007"]
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: expected)
    assert checks.check_postgres_version_deploy(None, databases=["default"]) is expected
