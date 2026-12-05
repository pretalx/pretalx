# U038 (Submission.editable) — Bộ test Phân hoạch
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
def test_U038_BB_01():
    assert _sub().editable is True


@pytest.mark.django_db
@freeze_time(T)
def test_U038_BB_02():
    sub = _sub(deadline=timezone.now() + DAY)
    sub.submission_type.requires_access_code = True
    assert _code(sub, timezone.now() + DAY).editable is True


@pytest.mark.django_db
@freeze_time(T)
def test_U038_BB_03():
    sub = _sub()
    sub.track = TrackFactory(event=sub.event, requires_access_code=True)
    assert _code(sub, timezone.now() - SEC).editable is False


@pytest.mark.django_db
@freeze_time(T)
def test_U038_BB_04():
    sub = _sub()
    sub.submission_type.requires_access_code = True
    assert sub.editable is False


@pytest.mark.django_db
@freeze_time(T)
def test_U038_BB_05():
    sub = _sub(deadline=timezone.now() - DAY)
    sub.submission_type.deadline = timezone.now() + DAY
    assert sub.editable is True


@pytest.mark.django_db
@freeze_time(T)
@pytest.mark.parametrize('state, flag, deadline_delta, expected', [('submitted', True, DAY, True), ('confirmed', True, None, True), ('rejected', True, None, False), ('submitted', False, None, False), ('draft', True, -DAY, False)], ids=['U038-BB-06', 'U038-BB-07', 'U038-BB-08', 'U038-BB-09', 'U038-BB-11'])
def test_editable_by_state_and_deadline(state, flag, deadline_delta, expected):
    deadline = None if deadline_delta is None else timezone.now() + deadline_delta
    assert _sub(state=state, flag=flag, deadline=deadline).editable is expected


def test_U038_BB_10():
    assert Submission().editable is True


@pytest.mark.django_db
@freeze_time(T)
def test_U038_BB_12():
    sub = _sub(deadline=timezone.now() - DAY)
    assert _code(sub, timezone.now() + DAY).editable is True


@pytest.mark.django_db
@freeze_time(T)
@pytest.mark.parametrize(
    "can_change, expected",
    [(True, True), (False, False)],
    ids=["U038-BB-13", "U038-BB-15"],
)
def test_editable_review_phase(can_change, expected):
    sub = _sub(state="submitted", deadline=timezone.now() - DAY)
    sub.event.active_review_phase.speakers_can_change_submissions = can_change
    assert sub.editable is expected


@pytest.mark.django_db
@freeze_time(T)
@pytest.mark.xfail(reason="NGHI LỖI: trả về None thay vì bool False trái chú thích -> bool", strict=True)
def test_U038_BB_14():
    sub = _sub(state="submitted", deadline=timezone.now() - DAY)
    sub.event.review_phases.update(is_active=False)
    assert sub.editable is False
