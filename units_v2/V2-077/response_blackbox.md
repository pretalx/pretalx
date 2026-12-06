# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-077` (`PretalxTable.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_077_PretalxTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Has_update_permission | P1: None → tự tính qua has_event_permission(update_permission); P2: bool (True/False) → dùng trực tiếp | không có |
| Has_delete_permission | P1: None → tự tính qua has_event_permission(delete_permission); P2: bool (True/False) → dùng trực tiếp | không có |
| Self.default_columns | P1: khác None (vd ["title"]) | P2: None → ImproperlyConfigured |
| Self._order_by (sau super().__init__) | P1: rỗng/falsy (None, ()) → gọi _reflect_data_ordering(); P2: truthy (vd ("title",)) → không gọi _reflect_data_ordering() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-077-BB-01` | Phân hoạch | has_update_permission: P1; has_delete_permission: P1; default_columns: P1; _order_by: P1 | DummyTable có default_columns=["title"], has_event_permission trả về True cho update và False cho delete, _order_by=None | DummyTable(event=ev, user=u, for_export=True) | Gọi has_event_permission cho cả update/delete, gán has_update_permission=True, has_delete_permission=False, for_export=True, gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-02` | Phân hoạch | has_update_permission: P2; has_delete_permission: P2; default_columns: P1; _order_by: P2 | DummyTable có default_columns=["title"], _order_by=("title",) | DummyTable(has_update_permission=False, has_delete_permission=True, order_by=("title",)) | Không gọi has_event_permission, gán has_update_permission=False, has_delete_permission=True, không gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-03` | Phân hoạch | default_columns: P2 | NoColsTable có default_columns=None | NoColsTable(has_update_permission=True, has_delete_permission=True) | Ném ImproperlyConfigured("NoColsTable must declare default_columns.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-04` | Phân hoạch | has_update_permission: P2; has_delete_permission: P1; default_columns: P1; _order_by: P1 | DummyTable có default_columns=["title"], _order_by=() | DummyTable(has_update_permission=True, has_delete_permission=None) | Chỉ gọi has_event_permission cho delete_permission, gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_077_PretalxTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_077_PretalxTable___init.py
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
```
