"""V2-255 (ColourColumn.render) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `value`, `record` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-255 (ColourColumn.render) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.common.tables import columns
from pretalx.common.tables.columns import ColourColumn


class _TrackObj:
    def __init__(self, color, name):
        self.color = color
        self.name = name

    def __str__(self):
        return self.name


def test_V2_255_BB_01(monkeypatch):
    dot_mock = MagicMock(return_value="<span>dot</span>")
    monkeypatch.setattr(columns, "color_dot", dot_mock)
    col = ColourColumn.__new__(ColourColumn)

    res = col.render(_TrackObj("#ff0000", "Python"), SimpleNamespace(color="#000000"))

    assert res == "<span>dot</span>"
    dot_mock.assert_called_once_with(color="#ff0000", label="Python")


def test_V2_255_BB_02(monkeypatch):
    dot_mock = MagicMock(return_value="<span>dot2</span>")
    monkeypatch.setattr(columns, "color_dot", dot_mock)
    col = ColourColumn.__new__(ColourColumn)

    res = col.render("Backend", SimpleNamespace(color="#00ff00"))

    assert res == "<span>dot2</span>"
    dot_mock.assert_called_once_with(color="#00ff00", label="Backend")


def test_V2_255_BB_03(monkeypatch):
    monkeypatch.setattr(columns, "color_dot", MagicMock())
    col = ColourColumn.__new__(ColourColumn)

    with pytest.raises(AttributeError):
        col.render("Backend", object())
