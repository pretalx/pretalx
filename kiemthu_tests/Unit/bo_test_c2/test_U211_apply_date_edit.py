# U211 (apply_date_edit) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from django.db import transaction
from pretalx.event.domain import event as event_domain


pytestmark = pytest.mark.unit

class _DummyQS:
    def __init__(self, items=(), exists_value=False, values=()):
        self._items = list(items)
        self._exists_value = exists_value
        self._values = list(values)
        self.filter_calls = []
        self.exclude_calls = []
        self.update_calls = []
        self.deleted = False

    def all(self):
        return self

    def __iter__(self):
        return iter(self._items)

    def visible(self):
        return list(self._items)

    def filter(self, *args, **kwargs):
        self.filter_calls.append((args, kwargs))
        return self

    def exclude(self, *args, **kwargs):
        self.exclude_calls.append((args, kwargs))
        return self

    def exists(self):
        return self._exists_value

    def values_list(self, *args, **kwargs):
        return list(self._values)

    def update(self, **kwargs):
        self.update_calls.append(kwargs)
        return 1

    def delete(self):
        self.deleted = True

class _DummyM2M:
    def __init__(self, values=()):
        self._values = list(values)
        self.added = []
        self.set_calls = []

    def add(self, *items):
        self.added.extend(items)

    def values_list(self, *args, **kwargs):
        return list(self._values)

    def set(self, items):
        self.set_calls.append(list(items))

def _make_record(**kwargs):
    saved = []
    deleted = []
    rec = SimpleNamespace(**kwargs)
    rec.saved = saved
    rec.deleted = deleted
    rec.save = lambda *a, **kw: saved.append((a, kw))
    rec.delete = lambda *a, **kw: deleted.append((a, kw))
    return rec


def test_apply_date_edit_returns_early_when_no_scheduled_talks():
    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(talks=_DummyQS(exists_value=False))
    )
    old_event = SimpleNamespace(date_from=dt.date(2025, 1, 1), date_to=dt.date(2025, 1, 3))

    assert event_domain.apply_date_edit(event, old_event) is None


def test_apply_date_edit_moves_slots_and_deschedules_when_shortened(monkeypatch):
    moved = []
    monkeypatch.setattr(
        event_domain, "_move_slots", lambda ev, delta: moved.append((ev, delta))
    )
    avail_qs = _DummyQS()
    monkeypatch.setattr(
        event_domain,
        "Availability",
        SimpleNamespace(objects=_DummyQS() if False else SimpleNamespace(filter=lambda *a, **kw: avail_qs)),
    )
    talks_qs = _DummyQS(exists_value=True)
    event = SimpleNamespace(
        date_from=dt.date(2025, 1, 2),
        date_to=dt.date(2025, 1, 3),
        wip_schedule=SimpleNamespace(talks=talks_qs),
    )
    old_event = SimpleNamespace(
        date_from=dt.date(2025, 1, 1),
        date_to=dt.date(2025, 1, 4),
    )

    event_domain.apply_date_edit(event, old_event)

    assert moved == [(event, dt.timedelta(days=1))]
    assert talks_qs.update_calls == [{"start": None, "end": None, "room": None}]
    assert avail_qs.deleted is True


def test_apply_date_edit_extends_without_moving_or_deleting(monkeypatch):
    moved = []
    monkeypatch.setattr(
        event_domain, "_move_slots", lambda ev, delta: moved.append((ev, delta))
    )
    talks_qs = _DummyQS(exists_value=True)
    event = SimpleNamespace(
        date_from=dt.date(2025, 1, 1),
        date_to=dt.date(2025, 1, 5),
        wip_schedule=SimpleNamespace(talks=talks_qs),
    )
    old_event = SimpleNamespace(
        date_from=dt.date(2025, 1, 1),
        date_to=dt.date(2025, 1, 3),
    )

    event_domain.apply_date_edit(event, old_event)

    assert moved == []
    assert talks_qs.update_calls == []
