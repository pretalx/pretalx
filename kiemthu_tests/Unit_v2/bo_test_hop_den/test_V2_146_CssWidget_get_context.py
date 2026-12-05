"""V2-146 (CssWidget.get_context) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): attrs["id"] (trong context["widget"]["attrs"]), subwidgets & self.widgets_names, `attrs["id"]` (trong `context["widget"]["attrs"]`), `subwidgets` & `self.widgets_names`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): attrs["aria-invalid"] (trong context["widget"]["attrs"]), `attrs["aria-invalid"]` (trong `context["widget"]["attrs"]`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from django import forms
import pytest
from pretalx.common.forms.widgets import CssWidget

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _patch_super_bva(monkeypatch, attrs, subwidgets):
    monkeypatch.setattr(
        forms.MultiWidget,
        "get_context",
        lambda self, name, value, in_attrs: {
            "widget": {"attrs": dict(attrs), "subwidgets": subwidgets}
        },
    )

def test_V2_146_BB_06_boundary_zero_subwidgets(monkeypatch):
    _patch_super_bva(monkeypatch, {"id": "id_css"}, [])
    widget = CssWidget()
    widget.widgets_names = []
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["subwidgets"] == []

def test_V2_146_BB_07_near_boundary_one_subwidget(monkeypatch):
    _patch_super_bva(monkeypatch, {"id": "id_css"}, [{"attrs": {}}])
    widget = CssWidget()
    widget.widgets_names = ["_0"]
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "id_css_0"

def test_V2_146_BB_08_near_boundary_two_subwidgets(monkeypatch):
    _patch_super_bva(monkeypatch, {"id": "id_css"}, [{"attrs": {}}, {"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert [sw["attrs"]["id"] for sw in ctx["widget"]["subwidgets"]] == [
        "id_css",
        "id_css_text",
    ]
