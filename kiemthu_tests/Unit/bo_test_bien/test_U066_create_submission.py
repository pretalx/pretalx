# U066 (create_submission) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('n_tags', [0, 1], ids=['U066-BB-06', 'U066-BB-08'])
def test_create_submission_tags(sig, n_tags):
    event = EventFactory()
    tags = [TagFactory(event=event) for _ in range(n_tags)]
    sub = SubmissionFactory.build(event=event, state="submitted")
    create_submission(submission=sub, user=UserFactory(), tags=tags)
    assert set(sub.tags.all()) == set(tags)


@pytest.mark.django_db
@pytest.mark.parametrize('n_speakers', [1, 2], ids=['U066-BB-07', 'U066-BB-09'])
def test_create_submission_speakers(sig, n_speakers):
    users = [UserFactory() for _ in range(n_speakers)]
    sub = SubmissionFactory.build(event=EventFactory(), state="submitted")
    create_submission(submission=sub, user=UserFactory(), speakers=users)
    assert {r.speaker.user for r in sub.speaker_roles.all()} == set(users)
    assert not sub.logged_actions().filter(action_type="pretalx.submission.speakers.add").exists()
