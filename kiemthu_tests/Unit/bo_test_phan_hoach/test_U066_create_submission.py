# U066 (create_submission) — Bộ test Phân hoạch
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
def test_U066_BB_01(sig, mocker):
    event = EventFactory()
    t1, t2 = TagFactory(event=event), TagFactory(event=event)
    ac = SubmitterAccessCodeFactory(event=event, maximum_uses=2, redeemed=0)
    user, a = UserFactory(), UserFactory()
    proc = mocker.patch.object(Submission, "process_image")
    queue = mocker.patch.object(dom, "queue_initial_mails")
    sub = SubmissionFactory.build(event=event, state="submitted", access_code=ac,
                                  image=SimpleUploadedFile("a.png", b"x"))
    result = create_submission(submission=sub, user=user, orga=False, tags=[t1, t2],
                               speakers=[a], invite_addresses=["x@y.org"], send_initial_mails=True)
    assert result is sub and sub.pk
    sig[0].send_robust.assert_not_called()
    assert sig[1].send_robust.call_args.kwargs["old_state"] is None
    assert set(sub.tags.all()) == {t1, t2}
    assert [r.speaker.user for r in sub.speaker_roles.all()] == [a]
    log = sub.logged_actions().get(action_type="pretalx.submission.create")
    assert log.person == user and log.is_orga_action is False
    proc.assert_called_once_with("image")
    assert SubmitterAccessCode.objects.get(pk=ac.pk).redeemed == 1
    assert sub.invitations.filter(email="x@y.org").exists()
    queue.assert_called_once_with(sub, person=user)


@pytest.mark.django_db
def test_U066_BB_02(sig, mocker):
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event, maximum_uses=1, redeemed=0)
    queue = mocker.patch.object(dom, "queue_initial_mails")
    sub = SubmissionFactory.build(event=event, state="draft", access_code=ac)
    create_submission(submission=sub, user=UserFactory())
    assert sub.pk
    sig[1].send_robust.assert_not_called()
    assert SubmitterAccessCode.objects.get(pk=ac.pk).redeemed == 0
    assert _logs(sub) == []
    assert not sub.tags.exists() and not sub.speaker_roles.exists()
    queue.assert_not_called()


@pytest.mark.django_db
def test_U066_BB_03(sig, mocker):
    orga = UserFactory()
    sub = SubmissionFactory(state="accepted")
    save = mocker.spy(sub, "save")
    create_submission(submission=sub, user=orga, orga=True)
    assert sig[0].send_robust.call_args.kwargs["new_state"] == "accepted"
    save.assert_not_called()
    assert sig[1].send_robust.call_args.kwargs["old_state"] is None
    assert _has_wip_slot(sub)
    assert sub.logged_actions().get(action_type="pretalx.submission.create").is_orga_action


@pytest.mark.django_db
def test_U066_BB_04(sig):
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event, maximum_uses=1, redeemed=1)
    sub = SubmissionFactory.build(event=event, state="submitted", access_code=ac)
    with pytest.raises(SubmissionError, match="This access code can no longer be used."):
        create_submission(submission=sub, user=UserFactory())
    assert sub.pk is not None


@pytest.mark.django_db
def test_U066_BB_05(sig):
    _veto(sig, "no")
    sub = SubmissionFactory.build(event=EventFactory(), state="accepted")
    with pytest.raises(SubmissionError, match="no"):
        create_submission(submission=sub, user=UserFactory())
    assert sub.pk is None
