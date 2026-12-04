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
@pytest.mark.parametrize(
    "state, flag, deadline_delta, expected",
    [
        ("submitted", True, DAY, True),
        ("confirmed", True, None, True),
        ("rejected", True, None, False),
        ("submitted", False, None, False),
        ("draft", True, -DAY, False),
        ("draft", True, dt.timedelta(0), True),
        ("draft", True, -SEC, False),
        ("draft", True, SEC, True),
    ],
    ids=["U038-BB-06", "U038-BB-07", "U038-BB-08", "U038-BB-09", "U038-BB-11", "U038-BB-16", "U038-BB-17", "U038-BB-18"],
)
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


@pytest.mark.parametrize(
    "code, expected",
    [
        ("ABCDEF", 1418553),
        ("BA", 34),
        ("AAAAAA", 0),
        ("000000", 34**6 - 1),
        ("AAAAAB", 1),
        ("000006", 1544804414),
        ("BAAAA", 1336336),
    ],
    ids=["U309-BB-01", "U309-BB-02", "U309-BB-05", "U309-BB-06", "U309-BB-08", "U309-BB-09", "U309-BB-11"],
)
def test_integer_uuid(code, expected):
    assert Submission(code=code).integer_uuid == expected


@pytest.mark.xfail(reason="NGHI LỖI: không xử lý ký tự ngoài charset (KeyError)", strict=True)
def test_U309_BB_03():
    assert isinstance(Submission(code="abcdef").integer_uuid, int)


@pytest.mark.xfail(reason="NGHI LỖI: vượt giới hạn int32 Engelsystem", strict=True)
@pytest.mark.parametrize("code", ["BAAAAAAA"], ids=["U309-BB-04"])
def test_integer_uuid_overflow_8(code):
    assert Submission(code=code).integer_uuid <= 2**31 - 1


@pytest.mark.xfail(reason="NGHI LỖI: vượt giới hạn int32 Engelsystem", strict=True)
def test_U309_BB_10():
    assert Submission(code="0000000").integer_uuid <= 2**31 - 1


@pytest.mark.xfail(reason="NGHI LỖI: không duy nhất với code rỗng/khác độ dài", strict=True)
def test_U309_BB_07():
    assert Submission(code="").integer_uuid != Submission(code="AAAAAA").integer_uuid


@pytest.mark.django_db
@pytest.mark.parametrize(
    "specs, expected",
    [
        ([("R1", "https://b.org", None)], ["R1"]),
        ([("R2", "", "slides.pdf")], ["R2"]),
        ([("R3", "", "None")], []),
        ([("R1", "https://b.org", None), ("R4", "https://a.org", None)], ["R4", "R1"]),
        ([], []),
        ([("R1", "https://b.org", None), ("R4", "https://a.org", None), ("R2", "", "slides.pdf")], ["R2", "R4", "R1"]),
    ],
    ids=["U198-BB-01", "U198-BB-02", "U198-BB-03", "U198-BB-04", "U198-BB-05", "U198-BB-06"],
)
def test_active_resources(specs, expected):
    sub = SubmissionFactory()
    names = {
        ResourceFactory(submission=sub, link=link, resource=file).pk: name
        for name, link, file in specs
    }
    assert [names[r.pk] for r in sub.active_resources] == expected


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
