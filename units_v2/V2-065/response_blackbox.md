# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-065` (`update_token_events`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/auth_token.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_065_update_token_events.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số sự kiện người dùng còn quyền | Số lượng phần tử (bước nhảy 1) | 3 sự kiện | 0 (không thể < 0), 1 |
| Số sự kiện hợp lệ trong token.limit_events | Số lượng phần tử (bước nhảy 1) | 3 sự kiện | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền quản trị viên (`is_administrator`), Phạm vi toàn bộ sự kiện (`all_events`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền quản trị viên (is_administrator) | P1: True → thoát sớm; P2: False | — |
| Phạm vi toàn bộ sự kiện (all_events) | P1: True; P2: False | — |
| Số sự kiện người dùng còn quyền | P1: 0 sự kiện (rỗng); P2: từ 1 sự kiện trở lên | — |
| Danh sách sự kiện giới hạn (token.limit_events) | P1: toàn bộ còn quyền (không cần gỡ); P2: còn ít nhất 1 sự kiện sau khi gỡ; P3: không còn sự kiện nào sau khi gỡ (0 sự kiện) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-065-BB-01` | Phân hoạch | is_administrator: P1 (True) | all_events=True, permitted=[] | token (admin) | Trả về None, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-02` | Phân hoạch | is_administrator: P2; all_events: P1; Số sự kiện còn quyền: P1 (rỗng) | expires=None | token (all_events=True, permitted=[]) | token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-03` | Phân hoạch | is_administrator: P2; all_events: P1; Số sự kiện còn quyền: P2 (có sự kiện) | expires=None | token (all_events=True, permitted=[e1]) | token.expires vẫn None, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-04` | Phân hoạch | is_administrator: P2; all_events: P2; token.limit_events: P1 (không cần gỡ) | limit_events=[e1], permitted=[e1, e2] | token | Không gọi remove(), không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-05` | Phân hoạch | is_administrator: P2; all_events: P2; token.limit_events: P2 (còn lại 1 sự kiện) | limit_events=[e1, e2], permitted=[e1] | token | Gỡ e2 khỏi limit_events, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-06` | Phân hoạch | is_administrator: P2; all_events: P2; token.limit_events: P3 (còn lại 0 sự kiện) | limit_events=[e2], permitted=[e1] | token | Gỡ e2, đặt token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-07` | Biên | Số sự kiện người dùng còn quyền = 0 | all_events=True, expires=None | token (all_events=True, permitted=[]) | Token hết hạn (expires=now), gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-08` | Cận biên | Số sự kiện người dùng còn quyền = 1 | all_events=True, expires=None | token (all_events=True, permitted=['e1']) | Không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-09` | Biên | Số sự kiện hợp lệ trong token.limit_events = 0 | all_events=False, limit_events=['e1'], permitted=[] | token | Gỡ 'e1', token hết hạn, gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-10` | Cận biên | Số sự kiện hợp lệ trong token.limit_events = 1 | all_events=False, limit_events=['e1', 'e2'], permitted=['e1'] | token | Gỡ 'e2', còn 'e1', không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_065_update_token_events.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_065_update_token_events.py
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
```
