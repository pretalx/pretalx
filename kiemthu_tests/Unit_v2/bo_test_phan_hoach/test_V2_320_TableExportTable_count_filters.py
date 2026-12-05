"""V2-320 (TableExportTable.count_filters) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: record.filters, record.table_class (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables.table_export import TableExportTable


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
