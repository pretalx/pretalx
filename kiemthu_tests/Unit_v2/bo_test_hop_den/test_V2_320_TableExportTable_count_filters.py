"""V2-320 (TableExportTable.count_filters) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): record.filters
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record.table_class
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.tables.table_export import TableExportTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_v2_320_bb_01_filters_none():
    get_defaults = MagicMock()
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters=None, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_not_called()

def test_v2_320_bb_02_all_filters_match_defaults():
    get_defaults = MagicMock(return_value={"state": ["submitted"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={"state": ["submitted"]}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_called_once_with(object)

def test_v2_320_bb_03_all_filters_differ_from_defaults():
    get_defaults = MagicMock(return_value={"state": ["submitted"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(
        filters={"state": ["accepted"], "track": "1"},
        table_class=object,
    )

    assert TableExportTable.count_filters(table, record) == 2
    get_defaults.assert_called_once_with(object)

def test_v2_320_bb_04_mixed_default_and_non_default_filters():
    get_defaults = MagicMock(return_value={"state": ["submitted"], "q": ["abc"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(
        filters={"state": "submitted", "q": "xyz"},
        table_class=object,
    )

    assert TableExportTable.count_filters(table, record) == 1

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
