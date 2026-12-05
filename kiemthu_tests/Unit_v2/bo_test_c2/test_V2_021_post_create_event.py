# U140 (post_create_event) — Bộ test Hộp trắng (C2)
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


def test_post_create_event_with_all_options_and_no_control_rights(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: False)

    created_teams = []

    class _OrganiserTeams:
        def create(self, **kwargs):
            team = SimpleNamespace(
                **kwargs,
                members=_DummyM2M(),
                limit_events=_DummyM2M(),
            )
            created_teams.append(team)
            return team

    processed_images = []
    saved_events = []
    cfp = _make_record(deadline=None)
    event = SimpleNamespace(
        name="PyCon",
        tz=dt.timezone.utc,
        cfp=cfp,
        display_settings={},
        logo="logo.png",
        process_image=lambda field: processed_images.append(field),
        save=lambda **kw: saved_events.append(kw),
        organiser=SimpleNamespace(teams=_OrganiserTeams()),
    )
    user = SimpleNamespace(teams=_DummyQS(exists_value=False))
    deadline = dt.datetime(2025, 6, 1, 12, 0)

    event_domain.post_create_event(
        event,
        user=user,
        deadline=deadline,
        display_settings={"schedule": "grid", "empty": ""},
    )

    assert cfp.deadline == dt.datetime(2025, 6, 1, 12, 0, tzinfo=dt.timezone.utc)
    assert len(cfp.saved) == 1
    assert event.display_settings == {"schedule": "grid"}
    assert saved_events == [{"update_fields": ["display_settings"]}]
    assert processed_images == ["logo"]
    assert len(created_teams) == 1
    assert created_teams[0].members.added == [user]
    assert created_teams[0].limit_events.added == [event]


def test_post_create_event_skips_optional_branches_and_existing_rights(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: False)

    saved_events = []
    event = SimpleNamespace(
        name="PyCon",
        tz=dt.timezone.utc,
        cfp=_make_record(deadline=None),
        display_settings={},
        logo=None,
        save=lambda **kw: saved_events.append(kw),
        organiser=SimpleNamespace(teams=None),
    )
    user = SimpleNamespace(teams=_DummyQS(exists_value=True))

    event_domain.post_create_event(
        event,
        user=user,
        deadline=None,
        display_settings={"unused": False},
    )
    event_domain.post_create_event(
        event,
        user=user,
        deadline=None,
        display_settings=None,
    )

    assert saved_events == []
