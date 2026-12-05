# U025 (missing_questions_for_speaker) — Bộ test Phân hoạch
import pytest
from django.contrib.auth.models import AnonymousUser
from pretalx.submission.domain.queries.question import (
    missing_questions_for_speaker,
    questions_for_user,
)
from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    TeamFactory,
    TrackFactory,
    UserFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _member(event, **team_kwargs):
    user = UserFactory()
    team = TeamFactory(organiser=event.organiser, all_events=True, **team_kwargs)
    team.members.add(user)
    return user, team

def _result(event, user):
    return set(questions_for_user(event, user))

@pytest.fixture
def speaker(event):
    return SpeakerFactory(event=event)

def _sub(event, speaker, **kwargs):
    sub = SubmissionFactory(event=event, **kwargs)
    sub.speakers.add(speaker)
    return sub

def _missing(event, speaker, questions):
    return missing_questions_for_speaker(
        speaker=speaker, submissions=event.submissions.all(), questions=questions
    )


@pytest.mark.django_db
def test_U025_BB_01(event, speaker):
    s1 = _sub(event, speaker)
    q = QuestionFactory(event=event)
    AnswerFactory(question=q, submission=s1, answer="abc")
    assert _missing(event, speaker, [q]) == []


@pytest.mark.django_db
def test_U025_BB_02(event, speaker):
    st1 = SubmissionTypeFactory(event=event)
    _sub(event, speaker, submission_type=st1)
    q = QuestionFactory(event=event, target="speaker")
    q.submission_types.add(st1)
    AnswerFactory(question=q, submission=None, speaker=speaker, answer="")
    assert _missing(event, speaker, [q]) == [q]


@pytest.mark.django_db
def test_U025_BB_03(event, speaker):
    q = QuestionFactory(event=event, target="reviewer")
    assert _missing(event, speaker, [q]) == []


@pytest.mark.django_db
def test_U025_BB_04(event, speaker):
    _sub(event, speaker)
    assert _missing(event, speaker, []) == []


@pytest.mark.django_db
def test_U025_BB_05(event, speaker):
    t1, t2 = TrackFactory(event=event), TrackFactory(event=event)
    _sub(event, speaker, track=t1)
    q = QuestionFactory(event=event)
    q.tracks.add(t2)
    assert _missing(event, speaker, [q]) == []


@pytest.mark.django_db
@pytest.mark.parametrize('dummy', [0], ids=['U025-BB-06'])
def test_missing_question_unanswered(event, speaker, dummy):
    _sub(event, speaker)
    q = QuestionFactory(event=event)
    assert _missing(event, speaker, [q]) == [q]
