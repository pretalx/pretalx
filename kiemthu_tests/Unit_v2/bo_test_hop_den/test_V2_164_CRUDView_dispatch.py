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
