"""V2-257 (TemplateColumn.value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.placeholder, Giá trị từ super().value(**kwargs)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
