# U028 (get_talk_warnings) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import warnings as warnings_domain


pytestmark = pytest.mark.unit

class _DummyAvailability:
    def __init__(self, should_contain=True):
        self._should_contain = should_contain

    def contains(self, other):
        return self._should_contain

class _DummyExistsQuery:
    def __init__(self, result=False):
        self._result = result

    def filter(self, **kwargs):
        return self

    def exclude(self, **kwargs):
        return self

    def exists(self):
        return self._result

class _DummyAllTalksQS(list):
    def filter(self, **kwargs):
        return self

    def select_related(self, *args):
        return self

    def with_sorted_speakers(self):
        return self

    def prefetch_related(self, *args):
        return self

    def exclude(self, **kwargs):
        return self

def _make_speaker(pk, name="Ada", code="ADA", full_availability=None):
    return SimpleNamespace(
        pk=pk,
        code=code,
        full_availability=full_availability or [],
        get_display_name=lambda: name,
    )

class _HashableNamespace(SimpleNamespace):
    def __hash__(self):
        return id(self)

    def __eq__(self, other):
        return self is other

def _make_talk(
    pk=1,
    start=dt.datetime(2025, 1, 1, 10, 0),
    real_end=dt.datetime(2025, 1, 1, 11, 0),
    room=None,
    speakers=None,
    requires_signup=False,
    signup_capacity=None,
    attendee_signup_flag=False,
    annotated_requires_signup=None,
):
    event = SimpleNamespace(get_feature_flag=lambda name: attendee_signup_flag)
    schedule = SimpleNamespace(event=event)
    submission = SimpleNamespace(
        sorted_speakers=speakers or [],
        requires_signup=requires_signup,
        attendee_signup_capacity=signup_capacity,
        orga_urls=SimpleNamespace(base="/orga/sub/1"),
    )
    talk = _HashableNamespace(
        pk=pk,
        start=start,
        real_end=real_end,
        room=room,
        room_id=getattr(room, "pk", None) if room else None,
        submission=submission,
        schedule=schedule,
        as_availability="avail-slot",
    )
    if annotated_requires_signup is not None:
        talk._annotated_requires_signup = annotated_requires_signup
    return talk


@pytest.mark.parametrize(
    "overrides",
    (
        {"start": None},
        {"submission": None},
        {"room": None},
    ),
)
def test_get_talk_warnings_returns_empty_for_incomplete_talk(overrides):
    room = SimpleNamespace(pk=1, name="Main", capacity=50, full_availability=[])
    talk = _make_talk(room=room)
    for k, v in overrides.items():
        setattr(talk, k, v)
    schedule = SimpleNamespace(use_room_availabilities=True)

    assert warnings_domain.get_talk_warnings(schedule, talk) == []


def test_get_talk_warnings_room_and_speaker_paths_with_bulk_maps():
    room = SimpleNamespace(
        pk=1,
        name="Main",
        capacity=100,
        full_availability=[_DummyAvailability(should_contain=False)],
    )
    sp_unavail_and_overlap = _make_speaker(
        10, "Alice", "ALC", full_availability=[_DummyAvailability(should_contain=False)]
    )
    sp_ok = _make_speaker(
        11, "Bob", "BOB", full_availability=[_DummyAvailability(should_contain=True)]
    )
    sp_empty_avail = _make_speaker(12, "Carol", "CRL", full_availability=[])

    talk = _make_talk(
        pk=1,
        room=room,
        speakers=[sp_unavail_and_overlap, sp_ok, sp_empty_avail],
    )
    schedule = SimpleNamespace(use_room_availabilities=True)

    result = warnings_domain.get_talk_warnings(
        schedule,
        talk,
        with_speakers=True,
        room_avails=None,
        room_overlap_ids={1},
        speaker_overlaps_by_talk={1: {10}},
    )

    types = [w["type"] for w in result]
    assert types == ["room", "room_overlap", "speaker", "speaker"]
    assert "Alice is not available" in result[2]["message"]
    assert "Alice is scheduled for another session" in result[3]["message"]


def test_get_talk_warnings_uses_db_overlap_queries_when_maps_not_provided(monkeypatch):
    room = SimpleNamespace(pk=1, name="Main", capacity=100, full_availability=[])
    speaker = _make_speaker(10, "Alice", "ALC", full_availability=[])
    talk = _make_talk(pk=1, room=room, speakers=[speaker])
    schedule = SimpleNamespace(use_room_availabilities=False)

    monkeypatch.setattr(
        warnings_domain.TalkSlot.objects,
        "filter",
        lambda **kw: _DummyExistsQuery(result=True),
    )

    result = warnings_domain.get_talk_warnings(
        schedule,
        talk,
        with_speakers=False,
        room_avails=[],
        room_overlap_ids=None,
        speaker_overlaps_by_talk=None,
    )

    assert [w["type"] for w in result] == ["room_overlap", "speaker"]


def test_get_talk_warnings_no_warnings_when_available_and_no_overlaps(monkeypatch):
    room = SimpleNamespace(pk=1, name="Main", capacity=100, full_availability=[])
    speaker = _make_speaker(10, "Alice", "ALC")
    talk = _make_talk(pk=1, room=room, speakers=[speaker])
    schedule = SimpleNamespace(use_room_availabilities=True)

    monkeypatch.setattr(
        warnings_domain.TalkSlot.objects,
        "filter",
        lambda **kw: _DummyExistsQuery(result=False),
    )

    result = warnings_domain.get_talk_warnings(
        schedule,
        talk,
        with_speakers=True,
        room_avails=[_DummyAvailability(should_contain=True)],
        room_overlap_ids=None,
        speaker_overlaps_by_talk=None,
    )

    assert result == []
