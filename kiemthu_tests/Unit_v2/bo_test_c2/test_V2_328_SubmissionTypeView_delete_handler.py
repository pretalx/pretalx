from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db.models.deletion import ProtectedError

from pretalx.orga.views import cfp as cfp_module
from pretalx.orga.views.cfp import SubmissionTypeView


def _parent_with_delete_handler():
    return next(
        cls for cls in SubmissionTypeView.__mro__[1:] if "delete_handler" in cls.__dict__
    )


def test_v2_328_c2_branch_true_cannot_delete(monkeypatch):
    """Phủ nhánh L652->L653 (True): can_delete_submission_type trả về False."""
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=False))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace()
    view.delete_view = MagicMock(return_value="DELETE_VIEW")
    request = SimpleNamespace()

    assert view.delete_handler(request) == "DELETE_VIEW"
    msg_error.assert_called_once()
    view.delete_view.assert_called_once_with(request)


def test_v2_328_c2_branch_false_super_succeeds(monkeypatch):
    """Phủ nhánh L652->L658 (False) bình thường: super().delete_handler thành công."""
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    monkeypatch.setattr(
        _parent_with_delete_handler(), "delete_handler", MagicMock(return_value="SUPER_OK")
    )

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace()
    view.delete_view = MagicMock()
    request = SimpleNamespace()

    assert view.delete_handler(request) == "SUPER_OK"
    msg_error.assert_not_called()
    view.delete_view.assert_not_called()


def test_v2_328_c2_branch_except_protected_error(monkeypatch):
    """Phủ nhánh except ProtectedError tại L660."""
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    monkeypatch.setattr(
        _parent_with_delete_handler(),
        "delete_handler",
        MagicMock(side_effect=ProtectedError("in use", set())),
    )

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace()
    view.delete_view = MagicMock(return_value="FALLBACK_VIEW")
    request = SimpleNamespace()

    assert view.delete_handler(request) == "FALLBACK_VIEW"
    msg_error.assert_called_once()
    view.delete_view.assert_called_once_with(request)
