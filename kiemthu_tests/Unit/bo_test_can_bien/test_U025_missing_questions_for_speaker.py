# U025 (missing_questions_for_speaker) — Bộ test Cận biên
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
def test_U025_BB_09(event, speaker):
    s1 = _sub(event, speaker)
    _sub(event, speaker)
    q = QuestionFactory(event=event)
    AnswerFactory(question=q, submission=s1, answer="abc")
    assert _missing(event, speaker, [q]) == [q]
