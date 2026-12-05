# V2-361 (correct_unverified_email) — Bộ test Hộp trắng (C2)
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


def test_V2_361_c2_non_unverified_raises(monkeypatch):
    """Phủ nhánh L271->L272 (Đúng): trạng thái khác UNVERIFIED."""
    _stub_atomic(monkeypatch)
    user = SimpleNamespace(
        email_verification_state=EmailVerificationState.VERIFIED,
        email="a@b.com",
        save=MagicMock(),
        log_action=MagicMock(),
    )
    with pytest.raises(VerificationError):
        correct_unverified_email(user, "c@d.com")


def test_V2_361_c2_unverified_success(monkeypatch):
    """Phủ nhánh L271->L275 (Sai) và đường không lỗi try."""
    _stub_atomic(monkeypatch)
    monkeypatch.setattr(ver_mod, "validate_email_unique", MagicMock())
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(
        email_verification_state=EmailVerificationState.UNVERIFIED,
        email="old@b.com",
        save=MagicMock(),
        log_action=MagicMock(),
    )
    correct_unverified_email(user, " NEW@B.COM ")

    assert user.email == "new@b.com"
    user.save.assert_called_once_with(update_fields=["email"])
    send_mock.assert_called_once_with(
        user, KIND_VERIFY, event=None, orga=False, free_pass=True
    )
    user.log_action.assert_called_once_with(
        "pretalx.user.email.verification.correct",
        data={"old_email": "old@b.com", "new_email": "new@b.com"},
    )


def test_V2_361_c2_validation_error_except(monkeypatch):
    """Phủ nhánh L278->L279 (except ValidationError)."""
    _stub_atomic(monkeypatch)
    monkeypatch.setattr(
        ver_mod, "validate_email_unique", MagicMock(side_effect=ValidationError("dup"))
    )
    user = SimpleNamespace(
        email_verification_state=EmailVerificationState.UNVERIFIED,
        email="old@b.com",
        save=MagicMock(),
        log_action=MagicMock(),
    )
    with pytest.raises(PendingEmailTakenError):
        correct_unverified_email(user, "dup@b.com")
