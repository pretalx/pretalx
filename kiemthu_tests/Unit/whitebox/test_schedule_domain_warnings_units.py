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


@pytest.mark.parametrize(
    ("flag", "room", "requires_signup", "annotated", "cap", "expected_len"),
    (
        (False, SimpleNamespace(name="R", capacity=10), True, None, 20, 0),
        (True, None, True, None, 20, 0),
        (True, SimpleNamespace(name="R", capacity=None), True, None, 20, 0),
        (True, SimpleNamespace(name="R", capacity=10), False, None, 20, 0),
        (True, SimpleNamespace(name="R", capacity=10), True, False, 20, 0),
        (True, SimpleNamespace(name="R", capacity=10), True, None, None, 0),
        (True, SimpleNamespace(name="R", capacity=20), True, None, 20, 0),
        (True, SimpleNamespace(name="R", capacity=10), False, True, 20, 1),
    ),
)
def test_signup_capacity_warnings_branches(
    flag, room, requires_signup, annotated, cap, expected_len
):
    talk = _make_talk(
        room=room,
        requires_signup=requires_signup,
        signup_capacity=cap,
        attendee_signup_flag=flag,
        annotated_requires_signup=annotated,
    )

    result = warnings_domain._signup_capacity_warnings(talk)

    assert len(result) == expected_len
    if expected_len:
        assert result[0]["type"] == "signup_room_too_small"


def test_get_all_talk_warnings_empty_talks(monkeypatch):
    rooms_qs = _DummyAllTalksQS([])
    rooms_qs.visible = lambda: rooms_qs
    schedule = SimpleNamespace(
        event=SimpleNamespace(
            get_feature_flag=lambda name: False,
            cfp=SimpleNamespace(request_availabilities=False),
            rooms=rooms_qs,
        ),
        talks=_DummyAllTalksQS([]),
        use_room_availabilities=False,
    )

    assert warnings_domain.get_all_talk_warnings(schedule) == {}


def test_get_all_talk_warnings_full_scan_and_filtered_scan(monkeypatch):
    room = SimpleNamespace(pk=1, name="Main", capacity=100, full_availability=[])
    talk_with_warning = _make_talk(pk=1, room=room)
    talk_clean = _make_talk(pk=2, room=room)
    talk_no_room_id = _make_talk(pk=3, room=room)
    talk_no_room_id.room_id = None

    rooms_qs = _DummyAllTalksQS([SimpleNamespace(pk=1, full_availability=[])])
    rooms_qs.visible = lambda: rooms_qs

    event = SimpleNamespace(
        get_feature_flag=lambda name: True,
        cfp=SimpleNamespace(request_availabilities=True),
        rooms=rooms_qs,
    )
    schedule = SimpleNamespace(
        event=event,
        talks=_DummyAllTalksQS([talk_with_warning, talk_clean, talk_no_room_id]),
        use_room_availabilities=True,
    )

    monkeypatch.setattr(
        warnings_domain, "annotate_slot_requires_signup", lambda qs: qs
    )
    monkeypatch.setattr(
        warnings_domain,
        "_compute_overlap_maps",
        lambda scan_set, subset_pks: ({1}, {}),
    )

    # Full scan
    full_result = warnings_domain.get_all_talk_warnings(schedule)
    assert list(full_result.keys()) == [talk_with_warning]
    assert full_result[talk_with_warning][0]["type"] == "room_overlap"

    # Incremental filtered scan
    filtered_result = warnings_domain.get_all_talk_warnings(
        schedule, filter_updated=dt.datetime(2025, 1, 1, 0, 0)
    )
    assert list(filtered_result.keys()) == [talk_with_warning]


def test_overlapping_pks_full_scan_and_subset_scan():
    entries = [
        (1, 10, 20),
        (2, 15, 25),  # overlaps 1
        (3, 30, 40),  # overlaps nothing
    ]

    assert list(warnings_domain._overlapping_pks(entries, None)) == [1, 2]
    assert list(warnings_domain._overlapping_pks(entries, {1, 3})) == [1]
    assert list(warnings_domain._overlapping_pks(entries, {3})) == []
