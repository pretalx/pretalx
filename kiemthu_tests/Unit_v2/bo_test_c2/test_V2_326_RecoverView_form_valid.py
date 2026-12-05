from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.text.phrases import phrases
from pretalx.orga.views import auth as auth_module
from pretalx.orga.views.auth import RecoverView


def test_v2_326_c2_branch_true_change_password_fails(monkeypatch):
    """Phủ nhánh L139->L142 (True): change_password_after_reset trả về False."""
    monkeypatch.setattr(auth_module, "change_password_after_reset", MagicMock(return_value=False))
    msg_success = MagicMock()
    monkeypatch.setattr(auth_module.messages, "success", msg_success)

    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "expired"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock(return_value="INVALID")
    form = SimpleNamespace(cleaned_data={"password": "pw"})

    assert view.form_valid(form) == "INVALID"
    view.token_invalid.assert_called_once_with()
    msg_success.assert_not_called()


def test_v2_326_c2_branch_false_change_password_succeeds(monkeypatch):
    """Phủ nhánh L139->L143 (False): change_password_after_reset trả về True."""
    monkeypatch.setattr(auth_module, "change_password_after_reset", MagicMock(return_value=True))
    msg_success = MagicMock()
    monkeypatch.setattr(auth_module.messages, "success", msg_success)
    monkeypatch.setattr(RecoverView.__mro__[1], "form_valid", MagicMock(return_value="OK"))

    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "ok"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock()
    form = SimpleNamespace(cleaned_data={"password": "pw"})

    assert view.form_valid(form) == "OK"
    msg_success.assert_called_once_with(view.request, phrases.cfp.auth_reset_success)
    view.token_invalid.assert_not_called()
