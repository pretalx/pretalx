# V2-146 (CssWidget.get_context) — Bộ test Hộp trắng (C2)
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


def test_c2_no_widget_id(monkeypatch):
    # L201->L206 (Sai)
    _patch_super(monkeypatch, {"aria-invalid": "true"}, [{"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, None)
    assert ctx["widget"]["has_error"] is True
    assert "id" not in ctx["widget"]["subwidgets"][0]["attrs"]


def test_c2_widget_id_with_zero_subwidgets(monkeypatch):
    # L201->L202 (Đúng), L202->L206 (thoát vòng lặp 0 lần)
    _patch_super(monkeypatch, {"id": "id_css"}, [])
    widget = CssWidget()
    widget.widgets_names = []
    ctx = widget.get_context("css", None, None)
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"] == []


def test_c2_widget_id_with_two_subwidgets(monkeypatch):
    # L201->L202 (Đúng), L202->L205 (lặp 2 lần), L202->L206 (thoát vòng lặp)
    _patch_super(monkeypatch, {"id": "id_css"}, [{"attrs": {}}, {"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, None)
    assert ctx["widget"]["has_error"] is False
    assert [s["attrs"]["id"] for s in ctx["widget"]["subwidgets"]] == [
        "id_css",
        "id_css_text",
    ]
