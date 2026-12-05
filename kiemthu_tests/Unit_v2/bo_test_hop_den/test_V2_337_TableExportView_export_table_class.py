"""V2-337 (TableExportView.export_table_class) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, self.request.GET.get("table") (khi self.object là None)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views

from pretalx.orga.views.exports import TableExportView

pytestmark = pytest.mark.unit

def test_v2_337_bb_01_object_present(monkeypatch):
    """V2-337-BB-01: self.object tồn tại -> trả về self.object.table_class."""
    my_table = object()
    view = TableExportView()
    view.object = SimpleNamespace(table_class=my_table)
    view.request = SimpleNamespace(event=SimpleNamespace(), GET={})
    get_table_mock = MagicMock()
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is my_table
    get_table_mock.assert_not_called()

def test_v2_337_bb_02_object_none_with_table_param(monkeypatch):
    """V2-337-BB-02: self.object là None, GET['table'] = 'submissions' -> gọi get_exportable_table."""
    sub_table = object()
    event = SimpleNamespace(slug="ev")
    view = TableExportView()
    view.object = None
    view.request = SimpleNamespace(event=event, GET={"table": "submissions"})
    get_table_mock = MagicMock(return_value=sub_table)
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is sub_table
    get_table_mock.assert_called_once_with(event, "submissions")

def test_v2_337_bb_03_object_none_without_table_param(monkeypatch):
    """V2-337-BB-03: self.object là None, GET không có 'table' -> gọi get_exportable_table(event, None)."""
    event = SimpleNamespace(slug="ev")
    view = TableExportView()
    view.object = None
    view.request = SimpleNamespace(event=event, GET={})
    get_table_mock = MagicMock(return_value=None)
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is None
    get_table_mock.assert_called_once_with(event, None)
