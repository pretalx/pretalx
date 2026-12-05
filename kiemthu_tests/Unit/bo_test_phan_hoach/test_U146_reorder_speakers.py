# U146 (reorder_speakers) — Bộ test Phân hoạch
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
def test_U146_BB_01():
    sub, (r1, r2) = _roles("A", "B")
    orga = UserFactory()
    reorder_speakers(sub, role_ids=[str(r2.pk), str(r1.pk)], person=orga)
    assert (_pos(r2), _pos(r1)) == (0, 1)
    assert _reorder_log(sub).data["changes"]["speakers"] == {"old": "- A\n- B", "new": "- B\n- A"}


@pytest.mark.django_db
def test_U146_BB_02():
    sub, (r1, r2) = _roles("A", "B")
    reorder_speakers(sub, role_ids=[str(r1.pk), str(r2.pk)], orga=False, person=r1.speaker.user)
    assert (_pos(r1), _pos(r2)) == (0, 1)
    assert _reorder_log(sub) is None


@pytest.mark.django_db
def test_U146_BB_03():
    sub, (r1, r2, r3) = _roles("A", "B", "C")
    reorder_speakers(sub, role_ids=[str(r2.pk)], person=UserFactory())
    assert (_pos(r2), _pos(r1), _pos(r3)) == (0, 0, 2)
    assert _reorder_log(sub).data["changes"]["speakers"]["new"] == "- B"


@pytest.mark.django_db
def test_U146_BB_04():
    sub, (r1, r2) = _roles("A", "B")
    reorder_speakers(sub, role_ids=[str(r1.pk), str(r1.pk)], person=UserFactory())
    assert _pos(r1) == 1
    assert _reorder_log(sub).data["changes"]["speakers"]["new"] == "- A\n- A"


@pytest.mark.django_db
def test_U146_BB_05(mocker):
    sub, _ = _roles("A", "B")
    bulk = mocker.patch("pretalx.submission.models.SpeakerRole.objects.bulk_update")
    with pytest.raises(ValueError, match="Unknown speaker role: '99999'"):
        reorder_speakers(sub, role_ids=["99999"])
    bulk.assert_not_called()


@pytest.mark.django_db
def test_U146_BB_06():
    sub, (r1,) = _roles("A")
    with pytest.raises(ValueError, match=f"Unknown speaker role: {r1.pk}"):
        reorder_speakers(sub, role_ids=[r1.pk])
