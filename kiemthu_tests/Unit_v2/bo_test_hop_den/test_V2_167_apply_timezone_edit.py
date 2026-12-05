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
