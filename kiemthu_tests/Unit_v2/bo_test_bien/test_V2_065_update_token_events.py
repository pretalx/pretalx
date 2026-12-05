"""V2-065 (update_token_events) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: token.user.get_events_with_any_permission(), token.limit_events so với permitted (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-065 (update_token_events) — Bộ test Giá trị biên & Cận biên (BVA)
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

    def all(self):
        return list(self._items)

    def remove(self, *items):
        for item in items:
            self._items.discard(item)

    def exists(self):
        return bool(self._items)


def _make_token(*, all_events=False, permitted=(), limit_events=()):
    user = SimpleNamespace(
        is_administrator=False,
        get_events_with_any_permission=lambda: list(permitted),
    )
    return SimpleNamespace(
        user=user,
        all_events=all_events,
        limit_events=_FakeLimitEvents(limit_events),
        expires=None,
        save=MagicMock(),
    )


def test_v2_065_bb_07_all_events_zero_permitted_boundary(monkeypatch):
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token(all_events=True, permitted=[])

    update_token_events(token)

    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])


def test_v2_065_bb_08_all_events_one_permitted_near_boundary():
    token = _make_token(all_events=True, permitted=["e1"])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()


def test_v2_065_bb_09_limited_events_zero_remaining_boundary(monkeypatch):
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token(all_events=False, permitted=[], limit_events=["e1"])

    update_token_events(token)

    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])


def test_v2_065_bb_10_limited_events_one_remaining_near_boundary():
    token = _make_token(all_events=False, permitted=["e1"], limit_events=["e1", "e2"])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()
