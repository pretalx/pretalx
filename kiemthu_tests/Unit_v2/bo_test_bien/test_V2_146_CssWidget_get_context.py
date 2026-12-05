"""V2-146 (CssWidget.get_context) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `attrs["id"]` (trong `context["widget"]["attrs"]`), `subwidgets` & `self.widgets_names` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-146 (CssWidget.get_context) — Bộ test Biên & Cận biên
from django import forms
import pytest
from pretalx.common.forms.widgets import CssWidget

pytestmark = pytest.mark.unit


def _patch_super(monkeypatch, attrs, subwidgets):
    monkeypatch.setattr(
        forms.MultiWidget,
        "get_context",
        lambda self, name, value, in_attrs: {
            "widget": {"attrs": dict(attrs), "subwidgets": subwidgets}
        },
    )


def test_V2_146_BB_06_boundary_zero_subwidgets(monkeypatch):
    _patch_super(monkeypatch, {"id": "id_css"}, [])
    widget = CssWidget()
    widget.widgets_names = []
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["subwidgets"] == []


def test_V2_146_BB_07_near_boundary_one_subwidget(monkeypatch):
    _patch_super(monkeypatch, {"id": "id_css"}, [{"attrs": {}}])
    widget = CssWidget()
    widget.widgets_names = ["_0"]
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "id_css_0"


def test_V2_146_BB_08_near_boundary_two_subwidgets(monkeypatch):
    _patch_super(monkeypatch, {"id": "id_css"}, [{"attrs": {}}, {"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert [sw["attrs"]["id"] for sw in ctx["widget"]["subwidgets"]] == [
        "id_css",
        "id_css_text",
    ]
