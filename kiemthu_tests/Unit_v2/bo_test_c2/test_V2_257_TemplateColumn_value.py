# V2-257 (TemplateColumn.value) — Bộ test Hộp trắng (C2)
import pytest
import django_tables2 as tables

from pretalx.common.tables.columns import TemplateColumn

pytestmark = pytest.mark.unit


def test_template_column_value_equals_placeholder_branch(monkeypatch):
    """Phủ nhánh L220->L221 (Đúng: result == self.placeholder)."""
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "N/A")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "N/A"

    assert col.value(value="x") == ""


def test_template_column_value_differs_from_placeholder_branch(monkeypatch):
    """Phủ nhánh L220->L222 (Sai: result != self.placeholder)."""
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "Real")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "N/A"

    assert col.value(value="x") == "Real"
