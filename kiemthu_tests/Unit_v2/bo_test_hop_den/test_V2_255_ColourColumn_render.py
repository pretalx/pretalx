"""V2-255 (ColourColumn.render) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value, record
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
