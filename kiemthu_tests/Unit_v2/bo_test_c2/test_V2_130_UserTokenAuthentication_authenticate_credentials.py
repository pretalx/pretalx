import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

import pretalx.api.auth as auth_module
from pretalx.api.auth import UserTokenAuthentication

FIXED_NOW = dt.datetime(2025, 1, 15, 12, 0, 0, tzinfo=dt.timezone.utc)


def _make_auth(monkeypatch, token=None, *, raise_not_found=False, is_orga=True):
    class FakeDoesNotExist(Exception):
        pass

    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.prefetch_related.return_value = qs
    if raise_not_found:
        qs.get.side_effect = FakeDoesNotExist()
    else:
        qs.get.return_value = token
    model = SimpleNamespace(
        DoesNotExist=FakeDoesNotExist,
        objects=SimpleNamespace(active=MagicMock(return_value=qs)),
    )
    monkeypatch.setattr(auth_module, "is_any_organiser", lambda u, o: is_orga)
    monkeypatch.setattr(auth_module, "now", lambda: FIXED_NOW)
    auth = UserTokenAuthentication()
    auth.get_model = MagicMock(return_value=model)
    return auth


def test_V2_130_C2_except_does_not_exist(monkeypatch):
    """Phủ nhánh except model.DoesNotExist (L35->L36)."""
    auth = _make_auth(monkeypatch, raise_not_found=True)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("bad")


def test_V2_130_C2_branch_L37_true_not_organiser(monkeypatch):
    """Phủ nhánh L37->L38 (if not is_any_organiser: Đúng)."""
    token = SimpleNamespace(user=SimpleNamespace(id=1), last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token=token, is_orga=False)
    with pytest.raises(exceptions.AuthenticationFailed, match="Invalid token."):
        auth.authenticate_credentials("key")


def test_V2_130_C2_branch_L37_false_L42_true(monkeypatch):
    """Phủ nhánh L37->L40 (Sai) và L42->L43 (Đúng: cập nhật last_used)."""
    user = SimpleNamespace(id=2)
    token = SimpleNamespace(user=user, last_used=None, save=MagicMock())
    auth = _make_auth(monkeypatch, token=token, is_orga=True)
    assert auth.authenticate_credentials("key") == (user, token)
    assert token.last_used == FIXED_NOW
    token.save.assert_called_once_with(update_fields=["last_used"])


def test_V2_130_C2_branch_L37_false_L42_false(monkeypatch):
    """Phủ nhánh L37->L40 (Sai) và L42->L46 (Sai: không cập nhật last_used)."""
    user = SimpleNamespace(id=3)
    recent = FIXED_NOW - dt.timedelta(seconds=10)
    token = SimpleNamespace(user=user, last_used=recent, save=MagicMock())
    auth = _make_auth(monkeypatch, token=token, is_orga=True)
    assert auth.authenticate_credentials("key") == (user, token)
    assert token.last_used == recent
    token.save.assert_not_called()
