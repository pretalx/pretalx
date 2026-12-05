# V2-362 (finalize_registration) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.person.domain import verification as ver_mod
from pretalx.person.domain.verification import KIND_VERIFY, finalize_registration


pytestmark = pytest.mark.unit


def test_V2_362_c2_promoted_early_return(monkeypatch):
    """Phủ nhánh L325->L326 (Đúng): promote_on_invitation_match trả về True."""
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", MagicMock(return_value=True))
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(pk=1)
    assert finalize_registration(user, invited_email="a@b.com") is None
    send_mock.assert_not_called()


def test_V2_362_c2_not_promoted_sends_mail(monkeypatch):
    """Phủ nhánh L325->L327 (Sai): promote_on_invitation_match trả về False."""
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", MagicMock(return_value=False))
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(pk=2)
    ev = SimpleNamespace(slug="ev")
    assert finalize_registration(user, event=ev, orga=True) is None
    send_mock.assert_called_once_with(user, KIND_VERIFY, event=ev, orga=True)
