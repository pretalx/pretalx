"""V2-041 (questions_for_user) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.is_anonymous, quyền orga_update_submission, is_reviewer(user,event), can_view_speaker_names(user,event) (khi restricted_reviewer), quyền update_question / orga_list_question / list_question, Question.limit_teams, Question.active / is_public / is_visible_to_reviewers / target
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
