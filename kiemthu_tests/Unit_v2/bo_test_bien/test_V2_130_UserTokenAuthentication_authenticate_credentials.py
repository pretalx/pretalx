"""V2-130 (UserTokenAuthentication.authenticate_credentials) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `token.last_used` (so với `timestamp - 1 phút`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock

import pretalx.api.auth as auth_module
from pretalx.api.auth import UserTokenAuthentication

FIXED_NOW = dt.datetime(2025, 1, 15, 12, 0, 0, tzinfo=dt.timezone.utc)


def _setup(monkeypatch, last_used):
    class FakeDoesNotExist(Exception):
        pass

    user = SimpleNamespace(id=10)
    token = SimpleNamespace(user=user, last_used=last_used, save=MagicMock())
    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.prefetch_related.return_value = qs
    qs.get.return_value = token
    model = SimpleNamespace(
        DoesNotExist=FakeDoesNotExist,
        objects=SimpleNamespace(active=MagicMock(return_value=qs)),
    )
    monkeypatch.setattr(auth_module, "is_any_organiser", lambda u, o: True)
    monkeypatch.setattr(auth_module, "now", lambda: FIXED_NOW)
    auth = UserTokenAuthentication()
    auth.get_model = MagicMock(return_value=model)
    return auth, user, token


def test_V2_130_BB_06_near_boundary_minus_61s_updates(monkeypatch):
    last_used = dt.datetime(2025, 1, 15, 11, 58, 59, tzinfo=dt.timezone.utc)
    auth, user, token = _setup(monkeypatch, last_used)
    assert auth.authenticate_credentials("k") == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])


def test_V2_130_BB_07_boundary_minus_60s_does_not_update(monkeypatch):
    last_used = dt.datetime(2025, 1, 15, 11, 59, 0, tzinfo=dt.timezone.utc)
    auth, user, token = _setup(monkeypatch, last_used)
    assert auth.authenticate_credentials("k") == (user, token)
    assert token.last_used == last_used
    token.save.assert_not_called()


def test_V2_130_BB_08_near_boundary_minus_59s_does_not_update(monkeypatch):
    last_used = dt.datetime(2025, 1, 15, 11, 59, 1, tzinfo=dt.timezone.utc)
    auth, user, token = _setup(monkeypatch, last_used)
    assert auth.authenticate_credentials("k") == (user, token)
    assert token.last_used == last_used
    token.save.assert_not_called()
