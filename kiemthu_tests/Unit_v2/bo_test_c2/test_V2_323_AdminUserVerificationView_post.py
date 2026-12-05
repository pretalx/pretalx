from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.text.phrases import phrases
from pretalx.orga.views import admin as admin_module
from pretalx.orga.views.admin import AdminUserVerificationView
from pretalx.person.enums import EmailVerificationState


def test_v2_323_c2_branch_true_valid_state(monkeypatch):
    """Phủ nhánh L237->L241 (True): state hợp lệ (VERIFIED)."""
    user = SimpleNamespace(code="U1")
    monkeypatch.setattr(admin_module, "get_object_or_404", MagicMock(return_value=user))
    set_state = MagicMock()
    monkeypatch.setattr(admin_module, "set_verification_state", set_state)
    msg_success = MagicMock()
    msg_error = MagicMock()
    monkeypatch.setattr(admin_module.messages, "success", msg_success)
    monkeypatch.setattr(admin_module.messages, "error", msg_error)
    monkeypatch.setattr(admin_module, "reverse", MagicMock(return_value="/u/U1"))
    monkeypatch.setattr(admin_module, "redirect", MagicMock(return_value="REDIRECT"))

    actor = SimpleNamespace(pk=1)
    request = SimpleNamespace(POST={"state": EmailVerificationState.VERIFIED}, user=actor)

    assert AdminUserVerificationView.post(SimpleNamespace(), request, code="U1") == "REDIRECT"
    set_state.assert_called_once_with(user, EmailVerificationState.VERIFIED, actor=actor)
    msg_success.assert_called_once_with(request, phrases.base.saved)
    msg_error.assert_not_called()


def test_v2_323_c2_branch_false_invalid_state(monkeypatch):
    """Phủ nhánh L237->L244 (False): state không hợp lệ."""
    user = SimpleNamespace(code="U1")
    monkeypatch.setattr(admin_module, "get_object_or_404", MagicMock(return_value=user))
    set_state = MagicMock()
    monkeypatch.setattr(admin_module, "set_verification_state", set_state)
    msg_success = MagicMock()
    msg_error = MagicMock()
    monkeypatch.setattr(admin_module.messages, "success", msg_success)
    monkeypatch.setattr(admin_module.messages, "error", msg_error)
    monkeypatch.setattr(admin_module, "reverse", MagicMock(return_value="/u/U1"))
    monkeypatch.setattr(admin_module, "redirect", MagicMock(return_value="REDIRECT"))

    request = SimpleNamespace(POST={"state": "unknown"}, user=SimpleNamespace(pk=1))

    assert AdminUserVerificationView.post(SimpleNamespace(), request, code="U1") == "REDIRECT"
    set_state.assert_not_called()
    msg_success.assert_not_called()
    msg_error.assert_called_once_with(request, phrases.base.error_saving_changes)
