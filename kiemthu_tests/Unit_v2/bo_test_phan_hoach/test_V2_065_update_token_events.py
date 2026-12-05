"""V2-065 (update_token_events) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: token.user.get_events_with_any_permission(), token.limit_events so với permitted, token.user.is_administrator, token.all_events (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-065 (update_token_events) — Bộ test Phân hoạch (Equivalence Partitioning)
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.person.domain import auth_token as auth_token_mod
from pretalx.person.domain.auth_token import update_token_events

pytestmark = pytest.mark.unit


class _FakeLimitEvents:
    def __init__(self, items):
        self._items = set(items)
        self.removed = []

    def all(self):
        return list(self._items)

    def remove(self, *items):
        self.removed.extend(items)
        for item in items:
            self._items.discard(item)

    def exists(self):
        return bool(self._items)


def _make_token(*, is_admin=False, all_events=False, permitted=(), limit_events=()):
    user = SimpleNamespace(
        is_administrator=is_admin,
        get_events_with_any_permission=lambda: list(permitted),
    )
    return SimpleNamespace(
        user=user,
        all_events=all_events,
        limit_events=_FakeLimitEvents(limit_events),
        expires=None,
        save=MagicMock(),
    )


def test_v2_065_bb_01_admin_token_untouched():
    token = _make_token(is_admin=True, all_events=True, permitted=[])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()


def test_v2_065_bb_02_all_events_no_permitted_expires(monkeypatch):
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token(all_events=True, permitted=[])

    update_token_events(token)

    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])


def test_v2_065_bb_03_all_events_still_has_permitted():
    token = _make_token(all_events=True, permitted=["e1"])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()


def test_v2_065_bb_04_limited_events_nothing_to_remove():
    token = _make_token(all_events=False, permitted=["e1", "e2"], limit_events=["e1"])
    update_token_events(token)
    assert token.limit_events.removed == []
    assert token.expires is None
    token.save.assert_not_called()


def test_v2_065_bb_05_limited_events_partial_removal_keeps_active():
    token = _make_token(all_events=False, permitted=["e1"], limit_events=["e1", "e2"])
    update_token_events(token)
    assert token.limit_events.removed == ["e2"]
    assert token.expires is None
    token.save.assert_not_called()


def test_v2_065_bb_06_limited_events_all_removed_expires(monkeypatch):
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token(all_events=False, permitted=["e1"], limit_events=["e2"])

    update_token_events(token)

    assert token.limit_events.removed == ["e2"]
    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])
