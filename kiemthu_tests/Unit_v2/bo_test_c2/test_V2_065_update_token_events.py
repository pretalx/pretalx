# V2-065 (update_token_events) — Bộ test Hộp trắng (C2)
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


def test_c2_admin_returns_early():
    # L14->L17 (T)
    token = _make_token(is_admin=True)
    update_token_events(token)
    token.save.assert_not_called()


def test_c2_all_events_empty_permitted_expires(monkeypatch):
    # L14->L18 (F), L18->L22 (T), L22->L23 (T)
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token(all_events=True, permitted=[])

    update_token_events(token)

    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])


def test_c2_all_events_non_empty_permitted_no_expire():
    # L14->L18 (F), L18->L22 (T), L22->L25 (F)
    token = _make_token(all_events=True, permitted=["e1"])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()


def test_c2_limited_events_no_removal_returns_early():
    # L14->L18 (F), L18->L26 (F), L28->L29 (T)
    token = _make_token(all_events=False, permitted=["e1"], limit_events=["e1"])
    update_token_events(token)
    assert token.limit_events.removed == []
    token.save.assert_not_called()


def test_c2_limited_events_removed_and_empty_expires(monkeypatch):
    # L14->L18 (F), L18->L26 (F), L28->L30 (F), L31->L32 (T)
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token(all_events=False, permitted=[], limit_events=["e1"])

    update_token_events(token)

    assert token.limit_events.removed == ["e1"]
    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])


def test_c2_limited_events_removed_and_still_exists():
    # L14->L18 (F), L18->L26 (F), L28->L30 (F), L31->exit (F)
    token = _make_token(all_events=False, permitted=["e1"], limit_events=["e1", "e2"])
    update_token_events(token)
    assert token.limit_events.removed == ["e2"]
    assert token.expires is None
    token.save.assert_not_called()
