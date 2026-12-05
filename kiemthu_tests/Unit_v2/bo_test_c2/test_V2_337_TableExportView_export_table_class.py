# V2-337 (TableExportView.export_table_class) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import TableExportView

pytestmark = pytest.mark.unit


def test_v2_337_c2_branch_true_object_exists(monkeypatch):
    """Nhánh C2: L75→L76 (Đúng) - self.object truthy."""
    tbl = object()
    view = TableExportView()
    view.object = SimpleNamespace(table_class=tbl)
    get_table_mock = MagicMock()
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is tbl
    get_table_mock.assert_not_called()


def test_v2_337_c2_branch_false_object_none(monkeypatch):
    """Nhánh C2: L75→L77 (Sai) - self.object falsy."""
    tbl = object()
    ev = SimpleNamespace()
    view = TableExportView()
    view.object = None
    view.request = SimpleNamespace(event=ev, GET={"table": "speakers"})
    get_table_mock = MagicMock(return_value=tbl)
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is tbl
    get_table_mock.assert_called_once_with(ev, "speakers")
