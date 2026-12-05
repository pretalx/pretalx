# V2-255 (ColourColumn.render) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.common.tables import columns
from pretalx.common.tables.columns import ColourColumn

pytestmark = pytest.mark.unit


class _Colored:
    color = "#123456"

    def __str__(self):
        return "Label"


def test_colour_column_render_value_has_color_branch(monkeypatch):
    """Phủ nhánh L139->L140 (Đúng: hasattr(value, 'color'))."""
    dot_mock = MagicMock(return_value="DOT1")
    monkeypatch.setattr(columns, "color_dot", dot_mock)
    col = ColourColumn.__new__(ColourColumn)

    assert col.render(_Colored(), SimpleNamespace(color="#999999")) == "DOT1"
    dot_mock.assert_called_once_with(color="#123456", label="Label")


def test_colour_column_render_fallback_record_color_branch(monkeypatch):
    """Phủ nhánh L139->L142 (Sai: value không có thuộc tính 'color')."""
    dot_mock = MagicMock(return_value="DOT2")
    monkeypatch.setattr(columns, "color_dot", dot_mock)
    col = ColourColumn.__new__(ColourColumn)

    assert col.render("Plain", SimpleNamespace(color="#abcdef")) == "DOT2"
    dot_mock.assert_called_once_with(color="#abcdef", label="Plain")
