# V2-251 (ActivityLog.detail_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.models import log as log_mod

pytestmark = pytest.mark.unit


def test_v2_251_c2_branch_true_has_event(monkeypatch):
    """Phủ nhánh 1: L107→L108 (Đúng: self.event truthy)."""
    calls = []

    def fake_reverse(name, kwargs=None):
        calls.append((name, kwargs))
        return f"/fake/{name}/{kwargs['event']}/{kwargs['pk']}"

    monkeypatch.setattr(log_mod, "reverse", fake_reverse)
    self_stub = SimpleNamespace(event=SimpleNamespace(slug="conf26"), pk=10)
    result = log_mod.ActivityLog.detail_url.func(self_stub)
    assert result == "/fake/orga:event.history.detail/conf26/10"
    assert calls == [("orga:event.history.detail", {"event": "conf26", "pk": 10})]


def test_v2_251_c2_branch_false_no_event(monkeypatch):
    """Phủ nhánh 2: L107→L112 (Sai: self.event là None)."""
    calls = []

    def fake_reverse(name, kwargs=None):
        calls.append((name, kwargs))
        return f"/fake/{name}/{kwargs['pk']}"

    monkeypatch.setattr(log_mod, "reverse", fake_reverse)
    self_stub = SimpleNamespace(event=None, pk=11)
    result = log_mod.ActivityLog.detail_url.func(self_stub)
    assert result == "/fake/orga:admin.log.detail/11"
    assert calls == [("orga:admin.log.detail", {"pk": 11})]
