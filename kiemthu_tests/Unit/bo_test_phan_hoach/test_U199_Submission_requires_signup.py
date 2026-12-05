# U199 (Submission.requires_signup) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.utils import timezone
from freezegun import freeze_time
from pretalx.submission.models import Submission
from tests.factories import (
    EventFactory,
    ResourceFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TrackFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


T = "2026-12-01 12:00:00"

DAY = dt.timedelta(days=1)

SEC = dt.timedelta(seconds=1)

def _sub(state="draft", deadline=None, flag=True, **kwargs):
    event = EventFactory(feature_flags={"speakers_can_edit_submissions": flag})
    event.cfp.deadline = deadline
    event.cfp.save()
    return SubmissionFactory(event=event, state=state, **kwargs)

def _code(sub, valid_until):
    sub.access_code = SubmitterAccessCodeFactory(event=sub.event, valid_until=valid_until)
    return sub


@pytest.mark.django_db
def test_U199_BB_01():
    sub = SubmissionFactory(attendee_signup_required=True)
    sub._annotated_requires_signup = False
    assert sub.requires_signup is False


@pytest.mark.django_db
@pytest.mark.parametrize(
    "attendee, track_req, type_req, expected",
    [
        (True, None, False, True),
        (False, True, False, False),
        (None, True, None, True),
        (None, False, True, True),
        (None, None, False, False),
    ],
    ids=["U199-BB-02", "U199-BB-03", "U199-BB-04", "U199-BB-05", "U199-BB-06"],
)
def test_requires_signup(attendee, track_req, type_req, expected):
    event = EventFactory()
    sub = Submission(event=event, attendee_signup_required=attendee)
    if track_req is not None:
        sub.track = TrackFactory(event=event, attendee_signup_required=track_req)
    if type_req is not None:
        sub.submission_type = SubmissionTypeFactory(event=event, attendee_signup_required=type_req)
    assert sub.requires_signup is expected
