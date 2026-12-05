from types import SimpleNamespace

from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable


def test_v2_161_bb_06_boundary_zero_available_columns(monkeypatch):
    monkeypatch.setattr(table_mod, "TablePreferencesForm", lambda table: ("form", table))
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None


def test_v2_161_bb_07_boundary_one_available_column(monkeypatch):
    monkeypatch.setattr(table_mod, "TablePreferencesForm", lambda table: ("form", table))
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["col1"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)
