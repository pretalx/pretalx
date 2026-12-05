# U049 (set_submission_state) — Bộ test Phân hoạch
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


@pytest.mark.django_db
def test_U049_BB_01(sig):
    sub = SubmissionFactory(state="accepted", pending_state="rejected")
    set_submission_state(sub, "accepted")
    sub.refresh_from_db()
    assert sub.pending_state is None
    sig[0].send_robust.assert_not_called()
    sig[1].send_robust.assert_not_called()
    sig[2].assert_not_called()
    assert _logs(sub) == []


@pytest.mark.django_db
def test_U049_BB_02(sig):
    sub = SubmissionFactory(state="draft")
    set_submission_state(sub, "submitted")
    sub.refresh_from_db()
    assert sub.state == "submitted"
    sig[0].send_robust.assert_not_called()
    sig[2].assert_not_called()
    assert _logs(sub) == []
    assert sig[1].send_robust.call_args.kwargs["old_state"] is None


@pytest.mark.django_db
def test_U049_BB_03(sig, mocker, django_capture_on_commit_callbacks):
    inval = mocker.patch.object(dom, "invalidate_unreleased_schedule_changes")
    orga = UserFactory()
    sub = SubmissionFactory(state="submitted", pending_state="accepted", is_featured=True)
    with django_capture_on_commit_callbacks(execute=True):
        set_submission_state(sub, "accepted", person=orga, orga=True, from_pending=True)
    sub.refresh_from_db()
    assert (sub.state, sub.pending_state, sub.is_featured) == ("accepted", None, True)
    log = sub.logged_actions().get(action_type="pretalx.submission.accept")
    assert log.person == orga and log.is_orga_action
    assert log.data == {"previous": "submitted", "from_pending": True}
    sig[2].assert_called_once_with(sub)
    assert inval.call_count == 1 and inval.call_args.args[0].pk == sub.event_id
    assert _has_wip_slot(sub)


@pytest.mark.django_db
def test_U049_BB_04(sig):
    sub = SubmissionFactory(state="submitted", is_featured=True)
    set_submission_state(sub, "rejected")
    sub.refresh_from_db()
    assert (sub.state, sub.is_featured) == ("rejected", False)
    assert sub.logged_actions().filter(action_type="pretalx.submission.reject").exists()
    sig[2].assert_called_once_with(sub)


@pytest.mark.django_db
def test_U049_BB_05(sig, mocker, django_capture_on_commit_callbacks):
    inval = mocker.patch.object(dom, "invalidate_unreleased_schedule_changes")
    sub = SubmissionFactory(state="accepted", is_featured=True)
    with django_capture_on_commit_callbacks(execute=True):
        set_submission_state(sub, "withdrawn")
    sub.refresh_from_db()
    assert sub.is_featured is False
    assert sub.logged_actions().filter(action_type="pretalx.submission.withdraw").exists()
    sig[2].assert_not_called()
    inval.assert_called_once()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "previous, new, action",
    [("confirmed", "accepted", "accept"), ("accepted", "confirmed", "confirm")],
    ids=["U049-BB-06", "U049-BB-07"],
)
def test_set_submission_state_no_mail(sig, previous, new, action):
    sub = SubmissionFactory(state=previous)
    set_submission_state(sub, new)
    sub.refresh_from_db()
    assert sub.state == new
    assert sub.logged_actions().filter(action_type=f"pretalx.submission.{action}").exists()
    sig[2].assert_not_called()


@pytest.mark.django_db
def test_U049_BB_08(sig):
    sub = SubmissionFactory(state="rejected")
    set_submission_state(sub, "submitted")
    sig[0].send_robust.assert_called_once()
    assert sub.logged_actions().filter(action_type="pretalx.submission.make_submitted").exists()
    sig[2].assert_not_called()


@pytest.mark.django_db
def test_U049_BB_09(sig):
    _veto(sig, "blocked")
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError, match="blocked"):
        set_submission_state(sub, "accepted")
    assert Submission.all_objects.get(pk=sub.pk).state == "submitted"


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: KeyError 'draft' trong log_actions, state đã lưu trước khi lỗi", strict=True)
def test_U049_BB_10(sig):
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError):
        set_submission_state(sub, "draft")


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra new_state hợp lệ, state rác được lưu rồi KeyError", strict=True)
def test_U049_BB_11(sig):
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError):
        set_submission_state(sub, "foo")
