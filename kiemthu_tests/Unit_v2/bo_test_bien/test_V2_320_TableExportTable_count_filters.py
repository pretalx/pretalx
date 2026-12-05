"""V2-320 (TableExportTable.count_filters) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: record.filters (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables.table_export import TableExportTable


def test_v2_320_bb_05_boundary_empty_filters():
    get_defaults = MagicMock()
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_not_called()


def test_v2_320_bb_06_boundary_one_filter():
    get_defaults = MagicMock(return_value={})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={"state": "accepted"}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 1


def test_v2_320_bb_07_boundary_two_filters():
    get_defaults = MagicMock(return_value={})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(
        filters={"state": "accepted", "track": "2"},
        table_class=object,
    )

    assert TableExportTable.count_filters(table, record) == 2
