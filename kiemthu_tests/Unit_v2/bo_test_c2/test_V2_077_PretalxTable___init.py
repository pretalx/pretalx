import pytest
from django.core.exceptions import ImproperlyConfigured

from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable


def _patch_base_init(monkeypatch):
    def fake_base_init(self, *args, **kwargs):
        self._order_by = kwargs.get("order_by")

    monkeypatch.setattr(table_mod.BaseTable, "__init__", fake_base_init)


def test_V2_077_C2_all_true_branches_except_improperly_configured(monkeypatch):
    # Nhánh L149→L150 (Đúng), L151→L152 (Đúng), L155→L159 (Sai), L160→L161 (Đúng)
    _patch_base_init(monkeypatch)
    calls = []
    reflected = []

    class DummyTable(PretalxTable):
        default_columns = ["title"]
        update_permission = "u.perm"
        delete_permission = "d.perm"

        def has_event_permission(self, perm):
            calls.append(perm)
            return True

        def _reflect_data_ordering(self):
            reflected.append(True)

    tbl = DummyTable()
    assert calls == ["u.perm", "d.perm"]
    assert tbl.has_update_permission is True
    assert tbl.has_delete_permission is True
    assert reflected == [True]


def test_V2_077_C2_all_false_branches_for_permissions_and_order_by(monkeypatch):
    # Nhánh L149→L151 (Sai), L151→L153 (Sai), L155→L159 (Sai), L160→thoát hàm (Sai)
    _patch_base_init(monkeypatch)
    calls = []
    reflected = []

    class DummyTable(PretalxTable):
        default_columns = ["title"]

        def has_event_permission(self, perm):
            calls.append(perm)
            return True

        def _reflect_data_ordering(self):
            reflected.append(True)

    tbl = DummyTable(
        has_update_permission=False,
        has_delete_permission=False,
        order_by=("title",),
    )
    assert calls == []
    assert tbl.has_update_permission is False
    assert tbl.has_delete_permission is False
    assert reflected == []


def test_V2_077_C2_branch_default_columns_none_raises(monkeypatch):
    # Nhánh L155→L156 (Đúng)
    _patch_base_init(monkeypatch)

    class BrokenTable(PretalxTable):
        default_columns = None

    with pytest.raises(ImproperlyConfigured, match="BrokenTable must declare default_columns."):
        BrokenTable(has_update_permission=False, has_delete_permission=False)
