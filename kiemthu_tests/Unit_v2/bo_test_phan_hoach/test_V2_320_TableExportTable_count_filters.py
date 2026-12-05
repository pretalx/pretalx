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
