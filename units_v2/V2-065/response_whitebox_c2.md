# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-065` (`update_token_events`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/domain/auth_token.py` (dòng 10–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_065_update_token_events.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-065-WB-01 | `START → 1 → 2 → EXIT` | L14→L17 (Đúng) |
| P2 | V2-065-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L14→L18 (Sai); L18→L22 (Đúng); L22→L23 (Đúng) |
| P3 | V2-065-WB-03 | `START → 1 → 3 → 4 → 6 → EXIT` | L14→L18 (Sai); L18→L22 (Đúng); L22→L25 (Sai) |
| P4 | V2-065-WB-04 | `START → 1 → 3 → 7 → 8 → EXIT` | L14→L18 (Sai); L18→L26 (Sai); L28→L29 (Đúng) |
| P5 | V2-065-WB-05 | `START → 1 → 3 → 7 → 9 → 10 → EXIT` | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→L32 (Đúng) |
| P6 | V2-065-WB-06 | `START → 1 → 3 → 7 → 9 → EXIT` | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-065-WB-01 | P1 | `test_c2_admin_returns_early` | token = _make_token(is_admin=True); update_token_events(token) | token.save.assert_not_called() | L14→L17 (Đúng) | Pass |
| V2-065-WB-02 | P2 | `test_c2_all_events_empty_permitted_expires` | fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc); token = _make_token(all_events=True, permitted=[]); update_token_events(token) | assert token.expires == fixed; token.save.assert_called_once_with(update_fields=['expires']) | L14→L18 (Sai); L18→L22 (Đúng); L22→L23 (Đúng) | Pass |
| V2-065-WB-03 | P3 | `test_c2_all_events_non_empty_permitted_no_expire` | token = _make_token(all_events=True, permitted=['e1']); update_token_events(token) | assert token.expires is None; token.save.assert_not_called() | L14→L18 (Sai); L18→L22 (Đúng); L22→L25 (Sai) | Pass |
| V2-065-WB-04 | P4 | `test_c2_limited_events_no_removal_returns_early` | token = _make_token(all_events=False, permitted=['e1'], limit_events=['e1']); update_token_events(token) | assert token.limit_events.removed == []; token.save.assert_not_called() | L14→L18 (Sai); L18→L26 (Sai); L28→L29 (Đúng) | Pass |
| V2-065-WB-05 | P5 | `test_c2_limited_events_removed_and_empty_expires` | fixed = datetime(2026, 5, 1, 12, 0, 0, tzinfo=timezone.utc); token = _make_token(all_events=False, permitted=[], limit_events=['e1']); update_token_events(token) | assert token.limit_events.removed == ['e1']; assert token.expires == fixed; token.save.assert_called_once_with(update_fields=['expires']) | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→L32 (Đúng) | Pass |
| V2-065-WB-06 | P6 | `test_c2_limited_events_removed_and_still_exists` | token = _make_token(all_events=False, permitted=['e1'], limit_events=['e1', 'e2']); update_token_events(token) | assert token.limit_events.removed == ['e2']; assert token.expires is None; token.save.assert_not_called() | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_065_update_token_events.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_065_update_token_events.py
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
```
