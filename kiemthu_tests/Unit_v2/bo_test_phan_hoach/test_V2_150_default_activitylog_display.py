"""V2-150 (default_activitylog_display) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `activitylog.action_type`, `activitylog.data` (khi `action_type` thuộc `TEMPLATE_LOG_NAMES`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-150 (default_activitylog_display) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def _patch_tables(monkeypatch, templates=None, aliases=None, names=None):
    monkeypatch.setattr(log_mod, "TEMPLATE_LOG_NAMES", templates or {})
    monkeypatch.setattr(log_mod, "LOG_ALIASES", aliases or {})
    monkeypatch.setattr(log_mod, "LOG_NAMES", names or {})


def test_V2_150_BB_01_template_with_all_placeholders(monkeypatch):
    _patch_tables(monkeypatch, templates={"evt.del": "Event {name} ({slug}) deleted."})
    al = SimpleNamespace(
        action_type="evt.del",
        data={"name": "Conf", "slug": "c26", "extra": 1},
    )
    assert log_mod.default_activitylog_display(None, al) == "Event Conf (c26) deleted."


def test_V2_150_BB_02_template_missing_placeholder_falls_back(monkeypatch):
    _patch_tables(
        monkeypatch,
        templates={"evt.del": "Event {name} ({slug})"},
        names={"evt.del": "Fallback text"},
    )
    al = SimpleNamespace(action_type="evt.del", data={"name": "Conf"})
    assert log_mod.default_activitylog_display(None, al) == "Fallback text"


def test_V2_150_BB_03_template_non_dict_data_returns_none_without_fallback(monkeypatch):
    _patch_tables(monkeypatch, templates={"evt.del": "Event {name}"})
    al = SimpleNamespace(action_type="evt.del", data=None)
    assert log_mod.default_activitylog_display(None, al) is None


def test_V2_150_BB_04_alias_lookup(monkeypatch):
    _patch_tables(
        monkeypatch,
        aliases={"old.act": "new.act"},
        names={"new.act": "Aliased message"},
    )
    al = SimpleNamespace(action_type="old.act", data=None)
    assert log_mod.default_activitylog_display(None, al) == "Aliased message"


def test_V2_150_BB_05_direct_log_names(monkeypatch):
    _patch_tables(monkeypatch, names={"cfp.update": "CfP updated."})
    al = SimpleNamespace(action_type="cfp.update", data=None)
    assert log_mod.default_activitylog_display(None, al) == "CfP updated."


def test_V2_150_BB_06_unknown_action_type(monkeypatch):
    _patch_tables(monkeypatch)
    al = SimpleNamespace(action_type="unknown.action", data={})
    assert log_mod.default_activitylog_display(None, al) is None
