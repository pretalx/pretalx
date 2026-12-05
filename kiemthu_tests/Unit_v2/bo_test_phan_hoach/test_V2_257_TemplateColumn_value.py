"""V2-257 (TemplateColumn.value) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.placeholder`, Giá trị từ `super().value(**kwargs)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-257 (TemplateColumn.value) — Bộ test Phân hoạch
import django_tables2 as tables

from pretalx.common.tables.columns import TemplateColumn


def test_V2_257_BB_01(monkeypatch):
    received = {}

    def _fake_value(self, **kwargs):
        received.update(kwargs)
        return "—"

    monkeypatch.setattr(tables.TemplateColumn, "value", _fake_value)
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "—"

    assert col.value(record="rec") == ""
    assert received == {"record": "rec"}


def test_V2_257_BB_02(monkeypatch):
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "Hello")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "—"

    assert col.value(record="rec") == "Hello"


def test_V2_257_BB_03(monkeypatch):
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "Hello")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = None

    assert col.value(record="rec") == "Hello"


def test_V2_257_BB_04(monkeypatch):
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: None)
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = None

    assert col.value(record="rec") == ""
