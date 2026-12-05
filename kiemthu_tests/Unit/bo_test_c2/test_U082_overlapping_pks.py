# U082 (_overlapping_pks) — Bộ test Hộp trắng (C2)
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


def test_overlapping_pks_full_scan_and_subset_scan():
    entries = [
        (1, 10, 20),
        (2, 15, 25),  # overlaps 1
        (3, 30, 40),  # overlaps nothing
    ]

    assert list(warnings_domain._overlapping_pks(entries, None)) == [1, 2]
    assert list(warnings_domain._overlapping_pks(entries, {1, 3})) == [1]
    assert list(warnings_domain._overlapping_pks(entries, {3})) == []
