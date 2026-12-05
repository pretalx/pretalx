# V2-167 (apply_timezone_edit) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.event.domain import event as event_domain

pytestmark = pytest.mark.unit


def _make_event(tz, first_slot=None):
    talks = SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: first_slot))
    return SimpleNamespace(tz=tz, wip_schedule=SimpleNamespace(talks=talks))


def test_c2_branch_no_first_slot(monkeypatch):
    # Phủ nhánh 1: L413->L414 (not first_slot Đúng)
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    ev = _make_event(dt.UTC, first_slot=None)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=1)))
    event_domain.apply_timezone_edit(ev, old_ev)
    assert moved == []


def test_c2_branch_delta_nonzero(monkeypatch):
    # Phủ nhánh 2: L413->L416 (Sai) và nhánh 3: L420->L421 (delta Đúng)
    moved = []
    monkeypatch.setattr(event_domain, "_make_naive", lambda d: d.replace(tzinfo=None))
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 12, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=1)))
    event_domain.apply_timezone_edit(ev, old_ev)
    assert moved == [((ev, dt.timedelta(hours=1)), {"past": True})]


def test_c2_branch_delta_zero(monkeypatch):
    # Phủ nhánh 2: L413->L416 (Sai) và nhánh 4: L420->thoát hàm (delta Sai)
    moved = []
    monkeypatch.setattr(event_domain, "_make_naive", lambda d: d.replace(tzinfo=None))
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 12, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.UTC)
    event_domain.apply_timezone_edit(ev, old_ev)
    assert moved == []
