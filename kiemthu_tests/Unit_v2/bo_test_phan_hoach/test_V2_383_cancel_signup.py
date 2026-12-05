"""V2-383 (cancel_signup) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `submission`, `user`, đăng ký đã xác nhận của `user` cho `submission` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import signup as signup_mod
from pretalx.submission.domain.signup import cancel_signup
from pretalx.submission.enums import AttendeeSignupStates


def test_V2_383_BB_01_no_confirmed_signup_returns_none(monkeypatch):
    submission = SimpleNamespace(pk=1)
    locked = SimpleNamespace(pk=1, locked=True)
    user = SimpleNamespace(pk=2)

    monkeypatch.setattr(signup_mod.transaction, "atomic", nullcontext)
    lock_mock = MagicMock(return_value=locked)
    get_mock = MagicMock(return_value=None)
    monkeypatch.setattr(signup_mod, "_lock_submission", lock_mock)
    monkeypatch.setattr(signup_mod, "get_confirmed_signup_for_user", get_mock)

    result = cancel_signup(submission, user=user)
    assert result is None
    lock_mock.assert_called_once_with(submission)
    get_mock.assert_called_once_with(locked, user)


def test_V2_383_BB_02_confirmed_signup_is_canceled_saved_and_logged(monkeypatch):
    submission = SimpleNamespace(pk=1)
    locked = SimpleNamespace(pk=1, locked=True)
    user = SimpleNamespace(pk=2)
    signup = SimpleNamespace(
        state=AttendeeSignupStates.CONFIRMED,
        save=MagicMock(),
        log_action=MagicMock(),
    )

    monkeypatch.setattr(signup_mod.transaction, "atomic", nullcontext)
    monkeypatch.setattr(signup_mod, "_lock_submission", lambda s: locked)
    monkeypatch.setattr(
        signup_mod, "get_confirmed_signup_for_user", lambda s, u: signup
    )

    result = cancel_signup(submission, user=user)
    assert result is signup
    assert signup.state == AttendeeSignupStates.CANCELED
    signup.save.assert_called_once_with(update_fields=["state"])
    signup.log_action.assert_called_once_with(".cancel", person=user)
