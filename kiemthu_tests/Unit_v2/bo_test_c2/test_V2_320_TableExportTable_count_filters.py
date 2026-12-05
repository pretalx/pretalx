from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import table_export as table_export_module
from pretalx.orga.tables.table_export import TableExportTable


def test_v2_320_c2_branch_true_empty_filters():
    """Phủ nhánh L77->L78 (True): record.filters rỗng."""
    get_defaults = MagicMock()
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_not_called()


def test_v2_320_c2_branch_false_counts_non_default_filters(monkeypatch):
    """Phủ nhánh L77->L79 (False) và cả 2 kết quả so sánh trong generator comprehension."""
    monkeypatch.setattr(table_export_module, "_as_values", lambda v: [str(v)])
    get_defaults = MagicMock(return_value={"a": ["1"], "b": ["2"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={"a": "1", "b": "99", "c": "3"}, table_class="MyTable")

    assert TableExportTable.count_filters(table, record) == 2
    get_defaults.assert_called_once_with("MyTable")
