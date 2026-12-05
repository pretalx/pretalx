# U145 (_signup_capacity_warnings) — Bộ test Hộp trắng (C2)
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
