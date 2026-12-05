"""V2-077 (PretalxTable.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): has_update_permission, has_delete_permission, self.default_columns, self._order_by (sau super().__init__)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.core.exceptions import ImproperlyConfigured

from pretalx.common.tables import table as table_mod

from pretalx.common.tables.table import PretalxTable

def _patch_base_init(monkeypatch):
    def fake_base_init(self, *args, **kwargs):
        self._super_args = (args, kwargs)
        self._order_by = kwargs.get("order_by")

    monkeypatch.setattr(table_mod.BaseTable, "__init__", fake_base_init)

def test_V2_077_BB_01_auto_permissions_and_reflect_ordering(monkeypatch):
    _patch_base_init(monkeypatch)
    perm_calls = []
    reflected = []

    class DummyTable(PretalxTable):
        default_columns = ["title"]
        update_permission = "event.update"
        delete_permission = "event.delete"

        def has_event_permission(self, perm):
            perm_calls.append(perm)
            return perm == "event.update"

        def _reflect_data_ordering(self):
            reflected.append(True)

    ev = SimpleNamespace(slug="conf")
    u = SimpleNamespace(email="a@b.c")
    tbl = DummyTable(event=ev, user=u, for_export=True)
    assert tbl.event is ev
    assert tbl.user is u
    assert tbl.for_export is True
    assert tbl._ordering_applied is False
    assert perm_calls == ["event.update", "event.delete"]
    assert tbl.has_update_permission is True
    assert tbl.has_delete_permission is False
    assert reflected == [True]

def test_V2_077_BB_02_explicit_permissions_and_existing_order_by(monkeypatch):
    _patch_base_init(monkeypatch)
    perm_calls = []
    reflected = []

    class DummyTable(PretalxTable):
        default_columns = ["title"]
        update_permission = "event.update"
        delete_permission = "event.delete"

        def has_event_permission(self, perm):
            perm_calls.append(perm)
            return True

        def _reflect_data_ordering(self):
            reflected.append(True)

    tbl = DummyTable(
        has_update_permission=False,
        has_delete_permission=True,
        order_by=("title",),
    )
    assert perm_calls == []
    assert tbl.has_update_permission is False
    assert tbl.has_delete_permission is True
    assert reflected == []

def test_V2_077_BB_03_missing_default_columns_raises(monkeypatch):
    _patch_base_init(monkeypatch)

    class NoColsTable(PretalxTable):
        default_columns = None

    with pytest.raises(ImproperlyConfigured, match="NoColsTable must declare default_columns."):
        NoColsTable(has_update_permission=True, has_delete_permission=True)

def test_V2_077_BB_04_mixed_permissions_and_empty_order_by(monkeypatch):
    _patch_base_init(monkeypatch)
    perm_calls = []
    reflected = []

    class DummyTable(PretalxTable):
        default_columns = ["title"]
        update_permission = "event.update"
        delete_permission = "event.delete"

        def has_event_permission(self, perm):
            perm_calls.append(perm)
            return True

        def _reflect_data_ordering(self):
            reflected.append(True)

    tbl = DummyTable(has_update_permission=True, has_delete_permission=None, order_by=())
    assert perm_calls == ["event.delete"]
    assert tbl.has_update_permission is True
    assert tbl.has_delete_permission is True
    assert reflected == [True]
