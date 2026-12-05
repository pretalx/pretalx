# U083 (available_submission_types_for_submitter) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from freezegun import freeze_time
from pretalx.common.exceptions import SubmissionError
from pretalx.submission.domain import submission as dom
from pretalx.submission.domain.submission import (
    available_submission_types_for_submitter,
    create_submission,
    reorder_speakers,
    set_pending_state,
    set_submission_state,
)
from pretalx.submission.models import Submission, SubmitterAccessCode
from tests.factories import (
    EventFactory,
    SpeakerFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TagFactory,
    UserFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


T = dt.datetime(2026, 5, 10, 12, 0, tzinfo=dt.UTC)

DAY = dt.timedelta(days=1)

SEC = dt.timedelta(seconds=1)

@pytest.fixture
def sig(mocker):
    before = mocker.patch.object(dom, "before_submission_state_change")
    after = mocker.patch.object(dom, "submission_state_change")
    before.send_robust.return_value = []
    after.send_robust.return_value = []
    mail = mocker.patch.object(dom, "send_state_mail")
    return before, after, mail

def _veto(sig, msg):
    sig[0].send_robust.return_value = [(None, SubmissionError(msg))]

def _logs(sub):
    return list(sub.logged_actions())

def _has_wip_slot(sub):
    sub = Submission.all_objects.select_related("event").get(pk=sub.pk)
    return sub.event.wip_schedule.talks.filter(submission=sub).exists()

def _roles(*names):
    sub = SubmissionFactory()
    roles = [
        SpeakerRoleFactory(submission=sub, position=i,
                           speaker=SpeakerFactory(event=sub.event, user__name=n))
        for i, n in enumerate(names)
    ]
    return sub, roles

def _pos(role):
    role.refresh_from_db()
    return role.position

def _reorder_log(sub):
    return sub.logged_actions().filter(action_type="pretalx.submission.speakers.reorder").first()

@pytest.fixture
def types_event(db):
    event = EventFactory()
    st1 = event.cfp.default_type
    return event, st1

def _cfp_deadline(event, deadline):
    event.cfp.deadline = deadline
    event.cfp.save()

def _call(event, **kwargs):
    with freeze_time(T):
        types, restricted = available_submission_types_for_submitter(event, **kwargs)
        return set(types), restricted


def test_U083_BB_01(types_event):
    event, st1 = types_event
    _cfp_deadline(event, None)
    SubmissionTypeFactory(event=event, requires_access_code=True)
    assert _call(event) == ({st1}, False)


def test_U083_BB_02(types_event):
    event, st1 = types_event
    _cfp_deadline(event, T + DAY)
    st2 = SubmissionTypeFactory(event=event, deadline=T - DAY)
    inst = SubmissionFactory.build(event=event, submission_type=st2)
    assert _call(event, instance=inst) == ({st1}, False)


def test_U083_BB_03(types_event):
    event, st1 = types_event
    _cfp_deadline(event, T + DAY)
    st1.deadline = T + DAY
    st1.save()
    st2 = SubmissionTypeFactory(event=event, deadline=T - DAY)
    inst = SubmissionFactory(event=event, submission_type=st2, state="submitted")
    with freeze_time(T):
        assert _call(event, instance=inst) == ({st1, st2}, False)


def test_U083_BB_04(types_event):
    event, st1 = types_event
    SubmissionTypeFactory(event=event)
    inst = SubmissionFactory(event=event, submission_type=st1, state="accepted")
    assert _call(event, instance=inst) == ({st1}, False)


def test_U083_BB_05(types_event):
    event, st1 = types_event
    _cfp_deadline(event, T - DAY)
    st2 = SubmissionTypeFactory(event=event)
    inst = SubmissionFactory(event=event, submission_type=st2, state="submitted")
    assert _call(event, instance=inst) == ({st2}, False)


def test_U083_BB_06(types_event):
    event, _ = types_event
    st3 = SubmissionTypeFactory(event=event, requires_access_code=True)
    ac = SubmitterAccessCodeFactory(event=event)
    ac.submission_types.add(st3)
    assert _call(event, access_code=ac) == ({st3}, True)


def test_U083_BB_07(types_event):
    event, st1 = types_event
    SubmissionTypeFactory(event=event, requires_access_code=True)
    ac = SubmitterAccessCodeFactory(event=event)
    assert _call(event, access_code=ac) == ({st1}, False)


@pytest.mark.parametrize('cfp_deadline, st2_deadline, expect_st1', [(T - DAY, T + DAY, False)], ids=['U083-BB-08'])
def test_available_types_deadlines(types_event, cfp_deadline, st2_deadline, expect_st1):
    event, st1 = types_event
    _cfp_deadline(event, cfp_deadline)
    expected = {st1} if expect_st1 else set()
    if st2_deadline is not None:
        st2 = SubmissionTypeFactory(event=event, deadline=st2_deadline)
        if st2_deadline >= T:
            expected.add(st2)
    assert _call(event) == (expected, False)
