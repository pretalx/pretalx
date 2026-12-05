"""V2-355 (Anonymise.get_context_data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.next_unanonymised`, `**kwargs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-355 (Anonymise.get_context_data) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.ui import Button
from pretalx.orga.views.submission import Anonymise


pytestmark = pytest.mark.unit


def _make_view(next_unanonymised):
    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = next_unanonymised
    return view


def test_V2_355_BB_01(monkeypatch):
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: dict(kw), raising=False)

    view = _make_view(next_unanonymised=None)
    ctx = view.get_context_data()

    assert len(ctx["submit_buttons"]) == 1
    btn = ctx["submit_buttons"][0]
    assert isinstance(btn, Button)
    assert btn.name == "action"
    assert btn.value == "save"


def test_V2_355_BB_02(monkeypatch):
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: dict(kw), raising=False)

    view = _make_view(next_unanonymised=SimpleNamespace(pk=7))
    ctx = view.get_context_data(extra="val")

    assert ctx["extra"] == "val"
    assert len(ctx["submit_buttons"]) == 2
    save_btn, next_btn = ctx["submit_buttons"]
    assert save_btn.name == "action" and save_btn.value == "save"
    assert next_btn.name == "action" and next_btn.value == "next"
    assert next_btn.color == "secondary"
    assert "Save and go to next unanonymised" in str(next_btn.label)
