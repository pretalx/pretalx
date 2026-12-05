from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.views.generic import CRUDView
from pretalx.common.views.mixins import ConfirmDialogMixin


def _make_view(is_generic, has_perm, obj=None):
    view = CRUDView()
    view.__dict__["is_generic"] = is_generic
    view.get_object = MagicMock(return_value=obj)
    view.get_permission_required = MagicMock(return_value="perm.code")
    view.has_permission = MagicMock(return_value=has_perm)
    view.permission_denied = MagicMock(return_value="FORBIDDEN")
    return view


def test_c2_l354_true_and_l356_true(monkeypatch):
    """Nhánh L354->L355 (Đúng) và L356->L357 (Đúng): tải object rồi từ chối quyền."""
    super_dispatch = MagicMock()
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    target = object()
    view = _make_view(is_generic=False, has_perm=False, obj=target)
    req = SimpleNamespace()

    assert view.dispatch(req, "a", b=2) == "FORBIDDEN"
    assert view.object is target
    view.get_object.assert_called_once_with()
    view.has_permission.assert_called_once_with("perm.code")
    view.permission_denied.assert_called_once_with()
    super_dispatch.assert_not_called()


def test_c2_l354_false_and_l356_false(monkeypatch):
    """Nhánh L354->L356 (Sai) và L356->L358 (Sai): bỏ qua get_object và gọi super().dispatch."""
    super_dispatch = MagicMock(return_value="DISPATCHED")
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    view = _make_view(is_generic=True, has_perm=True)
    req = SimpleNamespace()

    assert view.dispatch(req, "a", b=2) == "DISPATCHED"
    view.get_object.assert_not_called()
    view.has_permission.assert_called_once_with("perm.code")
    view.permission_denied.assert_not_called()
    super_dispatch.assert_called_once_with(req, "a", b=2)
