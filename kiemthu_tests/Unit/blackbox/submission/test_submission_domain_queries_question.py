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


def _member(event, **team_kwargs):
    user = UserFactory()
    team = TeamFactory(organiser=event.organiser, all_events=True, **team_kwargs)
    team.members.add(user)
    return user, team


def _result(event, user):
    return set(questions_for_user(event, user))


@pytest.mark.django_db
def test_U108_BB_01():
    event = EventFactory(review_phase__can_see_speaker_names=True)
    user, _ = _member(event, is_reviewer=True, can_change_submissions=False)
    q1 = QuestionFactory(event=event, is_visible_to_reviewers=True)
    q2 = QuestionFactory(event=event, target="reviewer")
    QuestionFactory(event=event, is_visible_to_reviewers=False)
    QuestionFactory(event=event, active=False, is_visible_to_reviewers=True)
    assert _result(event, user) == {q1, q2}


@pytest.mark.django_db
def test_U108_BB_02():
    event = EventFactory(review_phase__can_see_speaker_names=False)
    user, _ = _member(event, is_reviewer=True, can_change_submissions=False)
    q1 = QuestionFactory(event=event, is_public=True)
    QuestionFactory(event=event, is_public=False, is_visible_to_reviewers=True)
    assert _result(event, user) == {q1}


@pytest.mark.django_db
def test_U108_BB_03():
    event = EventFactory()
    user, t1 = _member(
        event, is_reviewer=True, can_change_submissions=True, can_change_event_settings=True
    )
    q1 = QuestionFactory(event=event, is_visible_to_reviewers=False)
    q1.limit_teams.add(t1)
    q2 = QuestionFactory(event=event, active=False)
    result = list(questions_for_user(event, user))
    assert set(result) == {q1, q2} and len(result) == 2


@pytest.mark.django_db
def test_U108_BB_04():
    event = EventFactory()
    user, _ = _member(event, can_change_submissions=True)
    t2 = TeamFactory(organiser=event.organiser, all_events=True)
    q1 = QuestionFactory(event=event)
    q1.limit_teams.add(t2)
    q2 = QuestionFactory(event=event, active=False)
    assert _result(event, user) == {q2}


@pytest.mark.django_db
def test_U108_BB_05():
    event = EventFactory(is_public=True)
    t1 = TeamFactory(organiser=event.organiser, all_events=True)
    q1 = QuestionFactory(event=event, is_public=True)
    QuestionFactory(event=event, is_public=False)
    q3 = QuestionFactory(event=event, is_public=True)
    q3.limit_teams.add(t1)
    assert _result(event, AnonymousUser()) == {q1}


@pytest.mark.django_db
def test_U108_BB_06():
    event = EventFactory(is_public=False)
    QuestionFactory(event=event, is_public=True)
    assert _result(event, UserFactory()) == set()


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
@pytest.mark.parametrize("dummy", [0, 1], ids=["U025-BB-06", "U025-BB-08"])
def test_missing_question_unanswered(event, speaker, dummy):
    _sub(event, speaker)
    q = QuestionFactory(event=event)
    assert _missing(event, speaker, [q]) == [q]


@pytest.mark.django_db
def test_U025_BB_07(event, speaker):
    q_sub = QuestionFactory(event=event)
    q_sp = QuestionFactory(event=event, target="speaker")
    assert _missing(event, speaker, [q_sub, q_sp]) == [q_sp]


@pytest.mark.django_db
def test_U025_BB_09(event, speaker):
    s1 = _sub(event, speaker)
    _sub(event, speaker)
    q = QuestionFactory(event=event)
    AnswerFactory(question=q, submission=s1, answer="abc")
    assert _missing(event, speaker, [q]) == [q]
