"""V2-146 (CssWidget.get_context) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `attrs["id"]` (trong `context["widget"]["attrs"]`), `subwidgets` & `self.widgets_names`, `attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-146 (CssWidget.get_context) — Bộ test Phân hoạch
from django import forms
import pytest
from pretalx.common.forms.widgets import CssWidget

pytestmark = pytest.mark.unit


def _patch_super(monkeypatch, attrs, subwidgets):
    def _fake_get_context(self, name, value, in_attrs):
        return {"widget": {"attrs": dict(attrs), "subwidgets": subwidgets}}

    monkeypatch.setattr(forms.MultiWidget, "get_context", _fake_get_context)


def test_V2_146_BB_01_with_id_no_error(monkeypatch):
    subwidgets = [{"attrs": {}}, {"attrs": {}}]
    _patch_super(monkeypatch, {"id": "id_css"}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "id_css"
    assert ctx["widget"]["subwidgets"][1]["attrs"]["id"] == "id_css_text"


def test_V2_146_BB_02_with_aria_invalid_and_id(monkeypatch):
    subwidgets = [{"attrs": {}}, {"attrs": {}}]
    _patch_super(monkeypatch, {"id": "id_css", "aria-invalid": "true"}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css", "aria-invalid": "true"})
    assert ctx["widget"]["has_error"] is True
    assert ctx["widget"]["subwidgets"][1]["attrs"]["id"] == "id_css_text"


def test_V2_146_BB_03_without_id(monkeypatch):
    subwidgets = [{"attrs": {"id": "orig"}}, {"attrs": {"id": "orig2"}}]
    _patch_super(monkeypatch, {}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {})
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "orig"
    assert ctx["widget"]["subwidgets"][1]["attrs"]["id"] == "orig2"


def test_V2_146_BB_04_empty_id(monkeypatch):
    subwidgets = [{"attrs": {"id": "orig"}}, {"attrs": {"id": "orig2"}}]
    _patch_super(monkeypatch, {"id": ""}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": ""})
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "orig"


def test_V2_146_BB_05_mismatched_subwidgets_length(monkeypatch):
    subwidgets = [{"attrs": {}}]
    _patch_super(monkeypatch, {"id": "id_css"}, subwidgets)
    widget = CssWidget()
    with pytest.raises(ValueError):
        widget.get_context("css", None, {"id": "id_css"})
