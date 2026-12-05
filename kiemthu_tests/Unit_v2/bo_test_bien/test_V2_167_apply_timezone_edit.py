"""V2-167 (apply_timezone_edit) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `event.wip_schedule.talks` (số slot có `start != None`), chênh lệch múi giờ (`old_event.tz` so với `event.tz`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-167 (apply_timezone_edit) — Bộ test Biên & Cận biên
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.event.domain import event as event_domain

pytestmark = pytest.mark.unit


def _make_event(tz, first_slot=None):
    talks = SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: first_slot))
    return SimpleNamespace(tz=tz, wip_schedule=SimpleNamespace(talks=talks))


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
