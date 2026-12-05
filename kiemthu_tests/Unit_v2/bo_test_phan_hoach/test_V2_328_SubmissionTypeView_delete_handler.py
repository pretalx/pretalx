"""V2-328 (SubmissionTypeView.delete_handler) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.object (trạng thái xóa được) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db.models.deletion import ProtectedError

from pretalx.orga.views import cfp as cfp_module
from pretalx.orga.views.cfp import SubmissionTypeView


def _parent_with_delete_handler():
    return next(
        cls for cls in SubmissionTypeView.__mro__[1:] if "delete_handler" in cls.__dict__
    )


def test_v2_328_bb_01_deletable_success(monkeypatch):
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    ok_resp = object()
    parent_handler = MagicMock(return_value=ok_resp)
    monkeypatch.setattr(_parent_with_delete_handler(), "delete_handler", parent_handler)

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock()
    request = SimpleNamespace()

    result = view.delete_handler(request, pk=1)

    assert result is ok_resp
    parent_handler.assert_called_once_with(request, pk=1)
    msg_error.assert_not_called()
    view.delete_view.assert_not_called()


def test_v2_328_bb_02_not_deletable_shows_error(monkeypatch):
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=False))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    parent_handler = MagicMock()
    monkeypatch.setattr(_parent_with_delete_handler(), "delete_handler", parent_handler)

    err_resp = object()
    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock(return_value=err_resp)
    request = SimpleNamespace()

    result = view.delete_handler(request, pk=1)

    assert result is err_resp
    msg_error.assert_called_once()
    assert msg_error.call_args[0][0] is request
    view.delete_view.assert_called_once_with(request, pk=1)
    parent_handler.assert_not_called()


def test_v2_328_bb_03_protected_error_race_fallback(monkeypatch):
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    parent_handler = MagicMock(side_effect=ProtectedError("protected", set()))
    monkeypatch.setattr(_parent_with_delete_handler(), "delete_handler", parent_handler)

    err_resp = object()
    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock(return_value=err_resp)
    request = SimpleNamespace()

    result = view.delete_handler(request, pk=1)

    assert result is err_resp
    msg_error.assert_called_once()
    view.delete_view.assert_called_once_with(request, pk=1)
