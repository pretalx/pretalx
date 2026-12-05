"""V2-361 (correct_unverified_email) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.email_verification_state, address, event, orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import ValidationError

from django.db import transaction

from pretalx.person.domain import verification as ver_mod

from pretalx.person.domain.verification import (
    KIND_VERIFY,
    PendingEmailTakenError,
    VerificationError,
    correct_unverified_email,
)

from pretalx.person.enums import EmailVerificationState

pytestmark = pytest.mark.unit

def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

def _make_user(state=EmailVerificationState.UNVERIFIED, email="old@example.com"):
    return SimpleNamespace(
        email_verification_state=state,
        email=email,
        save=MagicMock(),
        log_action=MagicMock(),
    )

def test_V2_361_BB_01(monkeypatch):
    _stub_atomic(monkeypatch)
    validate_mock = MagicMock()
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "validate_email_unique", validate_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user()
    result = correct_unverified_email(user, "  New@Example.COM  ")

    assert result is None
    validate_mock.assert_called_once_with("new@example.com", exclude_user=user)
    assert user.email == "new@example.com"
    user.save.assert_called_once_with(update_fields=["email"])
    send_mock.assert_called_once_with(
        user, KIND_VERIFY, event=None, orga=False, free_pass=True
    )
    user.log_action.assert_called_once_with(
        "pretalx.user.email.verification.correct",
        data={"old_email": "old@example.com", "new_email": "new@example.com"},
    )

def test_V2_361_BB_02(monkeypatch):
    _stub_atomic(monkeypatch)
    monkeypatch.setattr(ver_mod, "validate_email_unique", MagicMock())
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user()
    ev = SimpleNamespace(slug="ev1")
    correct_unverified_email(user, "ok@example.com", event=ev, orga=True)

    send_mock.assert_called_once_with(
        user, KIND_VERIFY, event=ev, orga=True, free_pass=True
    )

def test_V2_361_BB_03(monkeypatch):
    _stub_atomic(monkeypatch)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user(state=EmailVerificationState.VERIFIED)
    with pytest.raises(
        VerificationError,
        match="Only unverified accounts may correct their address directly",
    ):
        correct_unverified_email(user, "new@example.com")

    user.save.assert_not_called()
    send_mock.assert_not_called()
    user.log_action.assert_not_called()

def test_V2_361_BB_04(monkeypatch):
    _stub_atomic(monkeypatch)
    err = ValidationError("taken")
    monkeypatch.setattr(ver_mod, "validate_email_unique", MagicMock(side_effect=err))
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user()
    with pytest.raises(PendingEmailTakenError) as exc_info:
        correct_unverified_email(user, "taken@example.com")

    assert exc_info.value.__cause__ is err
    assert user.email == "old@example.com"
    user.save.assert_not_called()
    send_mock.assert_not_called()
    user.log_action.assert_not_called()
