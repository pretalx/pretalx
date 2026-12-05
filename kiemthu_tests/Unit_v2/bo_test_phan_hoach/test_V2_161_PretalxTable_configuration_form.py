from types import SimpleNamespace

from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable


def _patch_form(monkeypatch):
    created = []

    def fake_form(table):
        obj = ("form", table)
        created.append(obj)
        return obj

    monkeypatch.setattr(table_mod, "TablePreferencesForm", fake_form)
    return created


def test_v2_161_bb_01_not_configurable(monkeypatch):
    created = _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=False,
        default_columns=["title"],
        available_columns=["col1"],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    assert created == []


def test_v2_161_bb_02_no_default_and_no_available_columns(monkeypatch):
    created = _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    assert created == []


def test_v2_161_bb_03_only_default_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)


def test_v2_161_bb_04_only_available_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["extra"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)


def test_v2_161_bb_05_both_default_and_available_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=["extra"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)
