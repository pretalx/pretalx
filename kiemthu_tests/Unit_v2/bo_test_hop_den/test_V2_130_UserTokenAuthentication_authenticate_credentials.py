"""V2-130 (UserTokenAuthentication.authenticate_credentials) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): token.last_used (so với timestamp - 1 phút), `token.last_used` (so với `timestamp - 1 phút`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): key (tra cứu trong model.objects.active()), token.user (quyền is_any_organiser), `key` (tra cứu trong `model.objects.active()`), `token.user` (quyền `is_any_organiser`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from rest_framework import exceptions
import pretalx.api.auth as auth_module
from pretalx.api.auth import UserTokenAuthentication

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
