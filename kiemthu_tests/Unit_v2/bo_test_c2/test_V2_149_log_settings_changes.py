# V2-149 (log_settings_changes) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def _make_obj(old_css="old", new_css="new", log_ret=None):
    old_obj = SimpleNamespace(pk=7, custom_css=old_css)
    calls = []

    class _Obj:
        objects = SimpleNamespace(get=lambda pk: old_obj)

        def __init__(self):
            self.pk = 7
            self.custom_css = new_css

        def log_action(self, action, **kwargs):
            calls.append((action, kwargs))
            return log_ret

    return _Obj(), calls


def test_c2_css_changed_and_force_triggers_second_log(monkeypatch):
    # L183->L184 (Đúng), L189->L190 (Đúng)
    obj, calls = _make_obj(old_css="v1", new_css="v2", log_ret=None)
    snaps = [{"custom_css": "v1"}, {"custom_css": "v2"}]
    monkeypatch.setattr(log_mod, "settings_snapshot", lambda o, *f: snaps.pop(0))
    monkeypatch.setattr(log_mod, "custom_css_text", lambda c: f"text({c})")

    with log_mod.log_settings_changes(obj, "act", person="p", force=True):
        pass

    assert len(calls) == 2
    assert calls[0][1]["old_data"]["custom_css"] == "text(v1)"
    assert calls[0][1]["new_data"]["custom_css"] == "text(v2)"
    assert calls[1] == ("act", {"person": "p", "orga": True})


def test_c2_css_unchanged_and_no_second_log(monkeypatch):
    # L183->L186 (Sai), L189->thoát hàm (Sai)
    obj, calls = _make_obj(log_ret=None)
    snaps = [{"custom_css": "same"}, {"custom_css": "same"}]
    monkeypatch.setattr(log_mod, "settings_snapshot", lambda o, *f: snaps.pop(0))

    with log_mod.log_settings_changes(obj, "act", person="p", force=False):
        pass

    assert len(calls) == 1
