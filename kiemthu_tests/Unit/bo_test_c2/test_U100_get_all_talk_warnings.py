# U100 (get_all_talk_warnings) — Bộ test Hộp trắng (C2)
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
