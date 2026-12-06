# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-167` (`apply_timezone_edit`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_167_apply_timezone_edit.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lịch nói đã xếp (event.wip_schedule.talks có start) | Số lượng phần tử (bước nhảy 1) | 1 slot | 0 slot (không có lịch nói nào, không thể < 0), 1 slot |
| Độ lệch múi giờ theo phút (old_event.tz trừ event.tz) | Số nguyên (bước nhảy 1) | 120 phút | -1 phút, 0 phút, +1 phút |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Múi giờ mới (`event.tz`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lịch nói đã xếp (event.wip_schedule.talks có start) | P1: 0 slot → thoát sớm không gọi _move_slots; P2: có ít nhất 1 slot → tính độ lệch múi giờ | Không có |
| Múi giờ mới của sự kiện (event.tz) | P1: thông tin múi giờ hợp lệ (vd UTC) | Không có |
| Múi giờ cũ của sự kiện (old_event.tz) | P1: cùng độ lệch giờ với event.tz (delta == 0) → không gọi _move_slots; P2: lớn hơn event.tz (delta > 0) → gọi _move_slots với delta dương; P3: nhỏ hơn event.tz (delta < 0) → gọi _move_slots với delta âm | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-167-BB-01` | Phân hoạch | talks: P1 | Không có talk slot nào có start != None | event(tz=UTC+2), old_event(tz=UTC) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-02` | Phân hoạch | talks: P2; event.tz: P1; old_event.tz: P1 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+2), old_event(tz=UTC+2) | delta == 0, không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-03` | Phân hoạch | talks: P2; event.tz: P1; old_event.tz: P2 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC+2) | Gọi _move_slots(event, timedelta(hours=2), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-04` | Phân hoạch | talks: P2; event.tz: P1; old_event.tz: P3 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+3), old_event(tz=UTC+1) | Gọi _move_slots(event, timedelta(hours=-2), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-05` | Biên | talks: 0 slot (start != None) | wip_schedule.talks rỗng | event(tz=UTC+00:00), old_event(tz=UTC+00:01) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-06` | Cận biên | talks: 1 slot (start != None); offset: +1 phút | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC+00:01) | Gọi _move_slots(event, timedelta(minutes=1), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-07` | Biên | offset: 0 phút (delta == 0) | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-08` | Cận biên | offset: -1 phút (delta == -1m) | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+00:01), old_event(tz=UTC) | Gọi _move_slots(event, timedelta(minutes=-1), past=True) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_167_apply_timezone_edit.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_167_apply_timezone_edit.py
"""V2-167 (apply_timezone_edit) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.wip_schedule.talks (số slot có start != None), chênh lệch múi giờ (old_event.tz so với event.tz), `event.wip_schedule.talks` (số slot có `start != None`), chênh lệch múi giờ (`old_event.tz` so với `event.tz`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.event.domain import event as event_domain

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_event(tz, first_slot=None):
    talks = SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: first_slot))
    return SimpleNamespace(tz=tz, wip_schedule=SimpleNamespace(talks=talks))

def test_V2_167_BB_01(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    ev = _make_event(dt.timezone(dt.timedelta(hours=2)), first_slot=None)
    old_ev = SimpleNamespace(tz=dt.UTC)
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == []

def test_V2_167_BB_02(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 10, 0, 0, tzinfo=dt.UTC))
    tz = dt.timezone(dt.timedelta(hours=2))
    ev = _make_event(tz, first_slot=slot)
    old_ev = SimpleNamespace(tz=tz)
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == []

def test_V2_167_BB_03(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 10, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=2)))
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == [((ev, dt.timedelta(hours=2)), {"past": True})]

def test_V2_167_BB_04(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 10, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.timezone(dt.timedelta(hours=3)), first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=1)))
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == [((ev, dt.timedelta(hours=-2)), {"past": True})]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_167_BB_05(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    ev = _make_event(dt.UTC, first_slot=None)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(minutes=1)))
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == []

def test_V2_167_BB_06(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 10, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(minutes=1)))
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == [((ev, dt.timedelta(minutes=1)), {"past": True})]

def test_V2_167_BB_07(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 10, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.UTC)
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == []

def test_V2_167_BB_08(monkeypatch):
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 10, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.timezone(dt.timedelta(minutes=1)), first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.UTC)
    assert event_domain.apply_timezone_edit(ev, old_ev) is None
    assert moved == [((ev, dt.timedelta(minutes=-1)), {"past": True})]
```
