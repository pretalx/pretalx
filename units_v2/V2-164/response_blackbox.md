# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-164` (`CRUDView.dispatch`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_164_CRUDView_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.is_generic | P1: False → tải self.object = self.get_object(); P2: True → không gọi get_object() | Không có |
| Self.has_permission(...) | P1: True → gọi super().dispatch(request, *args, **kwargs); P2: False → trả về self.permission_denied() | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-164-BB-01` | Phân hoạch | is_generic: P2 (True); has_permission: P1 (True) | is_generic=True, has_permission -> True | view.dispatch(request, pk=1) | Không gọi get_object(), gọi super().dispatch(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-02` | Phân hoạch | is_generic: P1 (False); has_permission: P1 (True) | is_generic=False, get_object -> obj, has_permission -> True | view.dispatch(request, pk=1) | Gán view.object = obj, gọi super().dispatch(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-03` | Phân hoạch | is_generic: P2 (True); has_permission: P2 (False) | is_generic=True, has_permission -> False | view.dispatch(request) | Không gọi get_object(), không gọi super().dispatch, trả về permission_denied() | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-04` | Phân hoạch | is_generic: P1 (False); has_permission: P2 (False) | is_generic=False, get_object -> obj, has_permission -> False | view.dispatch(request) | Gán view.object = obj, không gọi super().dispatch, trả về permission_denied() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_164_CRUDView_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_164_CRUDView_dispatch.py
"""V2-164 (CRUDView.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.is_generic, self.has_permission(...)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.common.views.generic import CRUDView

from pretalx.common.views.mixins import ConfirmDialogMixin

def _make_view(is_generic, has_perm, obj_val=None):
    view = CRUDView()
    view.__dict__["is_generic"] = is_generic
    view.get_object = MagicMock(return_value=obj_val)
    view.get_permission_required = MagicMock(return_value="event.view")
    view.has_permission = MagicMock(return_value=has_perm)
    view.permission_denied = MagicMock(return_value="DENIED")
    return view

def test_v2_164_bb_01_generic_with_permission(monkeypatch):
    super_dispatch = MagicMock(return_value="OK")
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    view = _make_view(is_generic=True, has_perm=True)
    req = SimpleNamespace()

    assert view.dispatch(req, pk=1) == "OK"
    view.get_object.assert_not_called()
    view.has_permission.assert_called_once_with("event.view")
    super_dispatch.assert_called_once_with(req, pk=1)

def test_v2_164_bb_02_non_generic_with_permission(monkeypatch):
    super_dispatch = MagicMock(return_value="OK_OBJ")
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    sentinel = object()
    view = _make_view(is_generic=False, has_perm=True, obj_val=sentinel)
    req = SimpleNamespace()

    assert view.dispatch(req, pk=1) == "OK_OBJ"
    view.get_object.assert_called_once_with()
    assert view.object is sentinel
    super_dispatch.assert_called_once_with(req, pk=1)

def test_v2_164_bb_03_generic_without_permission(monkeypatch):
    super_dispatch = MagicMock(return_value="OK")
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    view = _make_view(is_generic=True, has_perm=False)
    req = SimpleNamespace()

    assert view.dispatch(req) == "DENIED"
    view.get_object.assert_not_called()
    view.permission_denied.assert_called_once_with()
    super_dispatch.assert_not_called()

def test_v2_164_bb_04_non_generic_without_permission(monkeypatch):
    super_dispatch = MagicMock(return_value="OK")
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    sentinel = object()
    view = _make_view(is_generic=False, has_perm=False, obj_val=sentinel)
    req = SimpleNamespace()

    assert view.dispatch(req) == "DENIED"
    view.get_object.assert_called_once_with()
    assert view.object is sentinel
    view.permission_denied.assert_called_once_with()
    super_dispatch.assert_not_called()
```
