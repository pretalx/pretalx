"""V2-149 (log_settings_changes) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Trạng thái custom_css trước/sau yield, force & kết quả obj.log_action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit

def _make_model_pair(old_css="old.css", new_css="new.css", log_return=None):
    old_obj = SimpleNamespace(pk=1, custom_css=old_css)
    calls = []

    class _FakeModel:
        objects = SimpleNamespace(get=lambda pk: old_obj)

        def __init__(self):
            self.pk = 1
            self.custom_css = new_css

        def log_action(self, action, **kwargs):
            calls.append((action, kwargs))
            return log_return

    return _FakeModel(), old_obj, calls

def test_V2_149_BB_01_css_unchanged_force_false(monkeypatch):
    obj, old_obj, calls = _make_model_pair(log_return=None)
    css_calls = []
    snapshots = [{"a": 1}, {"a": 2}]
    monkeypatch.setattr(log_mod, "settings_snapshot", lambda o, *f: snapshots.pop(0))
    monkeypatch.setattr(log_mod, "custom_css_text", lambda c: css_calls.append(c) or f"txt:{c}")

    with log_mod.log_settings_changes(obj, "evt.update", person="u1"):
        pass

    assert css_calls == []
    assert len(calls) == 1
    assert calls[0] == (
        "evt.update",
        {"person": "u1", "orga": True, "old_data": {"a": 1}, "new_data": {"a": 2}},
    )

def test_V2_149_BB_02_css_changed_force_true_log_truthy(monkeypatch):
    obj, old_obj, calls = _make_model_pair(old_css="a.css", new_css="b.css", log_return=object())
    received_forms = []
    snapshots = [{"custom_css": "a.css"}, {"custom_css": "b.css"}]

    def _snap(o, *forms):
        received_forms.append(forms)
        return snapshots.pop(0)

    monkeypatch.setattr(log_mod, "settings_snapshot", _snap)
    monkeypatch.setattr(log_mod, "custom_css_text", lambda c: f"css:{c}")

    with log_mod.log_settings_changes(obj, "evt.update", person="u1", forms=("f1",), force=True):
        pass

    assert received_forms == [("f1",), ("f1",)]
    assert len(calls) == 1
    assert calls[0][1]["old_data"]["custom_css"] == "css:a.css"
    assert calls[0][1]["new_data"]["custom_css"] == "css:b.css"

def test_V2_149_BB_03_force_true_log_none_calls_twice(monkeypatch):
    obj, old_obj, calls = _make_model_pair(log_return=None)
    snapshots = [{"a": 1}, {"a": 1}]
    monkeypatch.setattr(log_mod, "settings_snapshot", lambda o, *f: snapshots.pop(0))

    with log_mod.log_settings_changes(obj, "evt.update", person="u1", force=True):
        pass

    assert len(calls) == 2
    assert calls[1] == ("evt.update", {"person": "u1", "orga": True})
