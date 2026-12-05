# U038 (Submission.editable) — Bộ test Biên & Cận biên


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
@freeze_time(T)
@pytest.mark.parametrize('state, flag, deadline_delta, expected', [('draft', True, dt.timedelta(0), True), ('draft', True, -SEC, False), ('draft', True, SEC, True)], ids=['U038-BB-16', 'U038-BB-17', 'U038-BB-18'])
def test_editable_by_state_and_deadline(state, flag, deadline_delta, expected):
    deadline = None if deadline_delta is None else timezone.now() + deadline_delta
    assert _sub(state=state, flag=flag, deadline=deadline).editable is expected
