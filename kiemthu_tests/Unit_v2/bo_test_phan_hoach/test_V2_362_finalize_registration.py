"""V2-362 (finalize_registration) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `user`, `invited_email` (kết quả đối khớp lời mời), `event`, `orga` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-362 (finalize_registration) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.person.domain import verification as ver_mod
from pretalx.person.domain.verification import KIND_VERIFY, finalize_registration


pytestmark = pytest.mark.unit


def test_V2_362_BB_01(monkeypatch):
    promote_mock = MagicMock(return_value=True)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(email="inv@example.com")
    res = finalize_registration(user, invited_email="inv@example.com")

    assert res is None
    promote_mock.assert_called_once_with(user, "inv@example.com")
    send_mock.assert_not_called()


def test_V2_362_BB_02(monkeypatch):
    promote_mock = MagicMock(return_value=False)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(email="u@example.com")
    res = finalize_registration(user)

    assert res is None
    promote_mock.assert_called_once_with(user, None)
    send_mock.assert_called_once_with(user, KIND_VERIFY, event=None, orga=False)


def test_V2_362_BB_03(monkeypatch):
    promote_mock = MagicMock(return_value=False)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(email="u@example.com")
    ev = SimpleNamespace(slug="ev1")
    res = finalize_registration(
        user, event=ev, orga=True, invited_email="other@example.com"
    )

    assert res is None
    promote_mock.assert_called_once_with(user, "other@example.com")
    send_mock.assert_called_once_with(user, KIND_VERIFY, event=ev, orga=True)
