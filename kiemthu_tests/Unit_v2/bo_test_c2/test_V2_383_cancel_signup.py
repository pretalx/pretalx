from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import signup as signup_mod
from pretalx.submission.domain.signup import cancel_signup
from pretalx.submission.enums import AttendeeSignupStates


def _patch_atomic(monkeypatch):
    entered = []

    @contextmanager
    def fake_atomic():
        entered.append("enter")
        yield
        entered.append("exit")

    monkeypatch.setattr(signup_mod.transaction, "atomic", fake_atomic)
    return entered


def test_V2_383_C2_L105_true_not_signup(monkeypatch):
    """Phủ nhánh L105->L106 (Đúng): get_confirmed_signup_for_user trả None."""
    entered = _patch_atomic(monkeypatch)
    submission = SimpleNamespace(pk=10)
    locked = SimpleNamespace(pk=10)
    user = SimpleNamespace(pk=20)
    monkeypatch.setattr(signup_mod, "_lock_submission", MagicMock(return_value=locked))
    monkeypatch.setattr(
        signup_mod, "get_confirmed_signup_for_user", MagicMock(return_value=None)
    )

    assert cancel_signup(submission, user=user) is None
    assert entered == ["enter", "exit"]


def test_V2_383_C2_L105_false_cancels_signup(monkeypatch):
    """Phủ nhánh L105->L107 (Sai): tìm thấy signup đã xác nhận, cập nhật trạng thái và log."""
    entered = _patch_atomic(monkeypatch)
    submission = SimpleNamespace(pk=10)
    locked = SimpleNamespace(pk=10)
    user = SimpleNamespace(pk=20)
    signup = SimpleNamespace(
        state=AttendeeSignupStates.CONFIRMED,
        save=MagicMock(),
        log_action=MagicMock(),
    )
    monkeypatch.setattr(signup_mod, "_lock_submission", MagicMock(return_value=locked))
    monkeypatch.setattr(
        signup_mod, "get_confirmed_signup_for_user", MagicMock(return_value=signup)
    )

    result = cancel_signup(submission, user=user)
    assert result is signup
    assert entered == ["enter", "exit"]
    assert signup.state == AttendeeSignupStates.CANCELED
    signup.save.assert_called_once_with(update_fields=["state"])
    signup.log_action.assert_called_once_with(".cancel", person=user)
