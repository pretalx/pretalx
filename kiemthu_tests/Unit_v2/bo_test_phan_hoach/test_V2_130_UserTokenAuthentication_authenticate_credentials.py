"""V2-130 (UserTokenAuthentication.authenticate_credentials) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `token.last_used` (so với `timestamp - 1 phút`), `key` (tra cứu trong `model.objects.active()`), `token.user` (quyền `is_any_organiser`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

import pretalx.api.auth as auth_module
from pretalx.api.auth import UserTokenAuthentication

FIXED_NOW = dt.datetime(2025, 1, 15, 12, 0, 0, tzinfo=dt.timezone.utc)


def _make_model(token_or_exc):
    class FakeDoesNotExist(Exception):
        pass

    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.prefetch_related.return_value = qs
    if isinstance(token_or_exc, type) and issubclass(token_or_exc, Exception):
        qs.get.side_effect = FakeDoesNotExist()
    else:
        qs.get.return_value = token_or_exc
    objects = SimpleNamespace(active=MagicMock(return_value=qs))
    return SimpleNamespace(DoesNotExist=FakeDoesNotExist, objects=objects)


def _make_auth(monkeypatch, token_or_exc, *, is_orga=True):
    model = _make_model(token_or_exc)
    monkeypatch.setattr(auth_module, "is_any_organiser", lambda user, obj: is_orga)
    monkeypatch.setattr(auth_module, "now", lambda: FIXED_NOW)
    auth = UserTokenAuthentication()
    auth.get_model = MagicMock(return_value=model)
    return auth


def test_V2_130_BB_01_token_does_not_exist(monkeypatch):
    auth = _make_auth(monkeypatch, Exception)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("missing-key")


def test_V2_130_BB_02_user_not_organiser(monkeypatch):
    token = SimpleNamespace(user=SimpleNamespace(id=1), last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=False)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("non-orga-key")
    token.save.assert_not_called()


def test_V2_130_BB_03_valid_token_last_used_none(monkeypatch):
    user = SimpleNamespace(id=2)
    token = SimpleNamespace(user=user, last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=True)
    result = auth.authenticate_credentials("valid-key")
    assert result == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])


def test_V2_130_BB_04_valid_token_last_used_older_than_interval(monkeypatch):
    user = SimpleNamespace(id=3)
    old_ts = dt.datetime(2025, 1, 15, 11, 50, 0, tzinfo=dt.timezone.utc)
    token = SimpleNamespace(user=user, last_used=old_ts, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=True)
    result = auth.authenticate_credentials("valid-key")
    assert result == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])


def test_V2_130_BB_05_valid_token_last_used_within_interval(monkeypatch):
    user = SimpleNamespace(id=4)
    recent_ts = dt.datetime(2025, 1, 15, 11, 59, 30, tzinfo=dt.timezone.utc)
    token = SimpleNamespace(user=user, last_used=recent_ts, save=MagicMock())
    auth = _make_auth(monkeypatch, token, is_orga=True)
    result = auth.authenticate_credentials("valid-key")
    assert result == (user, token)
    assert token.last_used == recent_ts
    token.save.assert_not_called()
