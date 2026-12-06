"""V2-065 (update_token_events) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số sự kiện người dùng còn quyền, Số sự kiện hợp lệ còn lại trong limit_events
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Quyền quản trị viên (is_administrator), Phạm vi toàn bộ sự kiện (all_events)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.person.domain import auth_token as auth_token_mod
from pretalx.person.domain.auth_token import update_token_events

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _FakeLimitEvents_bva:
    def __init__(self, items):
        self._items = set(items)

    def all(self):
        return list(self._items)

    def remove(self, *items):
        for item in items:
            self._items.discard(item)

    def exists(self):
        return bool(self._items)

def _make_token_bva(*, all_events=False, permitted=(), limit_events=()):
    user = SimpleNamespace(
        is_administrator=False,
        get_events_with_any_permission=lambda: list(permitted),
    )
    return SimpleNamespace(
        user=user,
        all_events=all_events,
        limit_events=_FakeLimitEvents_bva(limit_events),
        expires=None,
        save=MagicMock(),
    )

def test_v2_065_bb_07_all_events_zero_permitted_boundary(monkeypatch):
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token_bva(all_events=True, permitted=[])

    update_token_events(token)

    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])

def test_v2_065_bb_08_all_events_one_permitted_near_boundary():
    token = _make_token_bva(all_events=True, permitted=["e1"])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()

def test_v2_065_bb_09_limited_events_zero_remaining_boundary(monkeypatch):
    fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(auth_token_mod, "now", lambda: fixed)
    token = _make_token_bva(all_events=False, permitted=[], limit_events=["e1"])

    update_token_events(token)

    assert token.expires == fixed
    token.save.assert_called_once_with(update_fields=["expires"])

def test_v2_065_bb_10_limited_events_one_remaining_near_boundary():
    token = _make_token_bva(all_events=False, permitted=["e1"], limit_events=["e1", "e2"])
    update_token_events(token)
    assert token.expires is None
    token.save.assert_not_called()
