from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable


def test_c2_l375_true_not_configurable(monkeypatch):
    """Nhánh L375->L376 (Đúng): self.configurable là False."""
    form_cls = MagicMock()
    monkeypatch.setattr(table_mod, "TablePreferencesForm", form_cls)
    tbl = SimpleNamespace(
        configurable=False,
        default_columns=["a"],
        available_columns=["b"],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    form_cls.assert_not_called()


def test_c2_l380_true_no_columns(monkeypatch):
    """Nhánh L375->L377 (Sai) và L380->L381 (Đúng): không có default_columns và available_columns rỗng."""
    form_cls = MagicMock()
    monkeypatch.setattr(table_mod, "TablePreferencesForm", form_cls)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=None,
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    form_cls.assert_not_called()


def test_c2_l380_false_has_default_columns(monkeypatch):
    """Nhánh L375->L377 (Sai) và L380->L383 (Sai qua has_default_columns)."""
    sentinel = object()
    form_cls = MagicMock(return_value=sentinel)
    monkeypatch.setattr(table_mod, "TablePreferencesForm", form_cls)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is sentinel
    form_cls.assert_called_once_with(table=tbl)


def test_c2_l380_false_has_hidden_columns(monkeypatch):
    """Nhánh L375->L377 (Sai) và L380->L383 (Sai qua has_hidden_columns)."""
    sentinel = object()
    form_cls = MagicMock(return_value=sentinel)
    monkeypatch.setattr(table_mod, "TablePreferencesForm", form_cls)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["hidden1"],
    )
    assert PretalxTable.configuration_form.func(tbl) is sentinel
    form_cls.assert_called_once_with(table=tbl)
