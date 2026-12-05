# U192 (shred_user) — Bộ test Biên & Cận biên


import pytest


from django.core.files.base import ContentFile


from pretalx.common.exceptions import UserDeletionError


from pretalx.common.models import ActivityLog


from pretalx.person.domain import user as user_domain


from pretalx.person.domain.user import shred_user


from pretalx.person.models import User


from pretalx.submission.models import Answer, Feedback


from tests.factories import (
    AnswerFactory,
    FeedbackFactory,
    QuestionFactory,
    ReviewFactory,
    SpeakerFactory,
    SubmissionFactory,
    TeamFactory,
    UserFactory,
)


def _review_answer(user, with_file=True):
    review = ReviewFactory(user=user)
    question = QuestionFactory(event=review.submission.event, target="reviewer", variant="file")
    answer = AnswerFactory(question=question, review=review, submission=None)
    if with_file:
        answer.answer_file.save("a.pdf", ContentFile(b"x"))
    return answer


@pytest.fixture
def spies(mocker):
    return (
        mocker.spy(Answer, "delete"),
        mocker.spy(Answer, "delete_files"),
        mocker.patch.object(user_domain.delete_user_signal, "send"),
    )


def _speaker_submission(user):
    SubmissionFactory().speakers.add(SpeakerFactory(user=user))


def _team(user):
    TeamFactory().members.add(user)


def _speaker_answer(user):
    profile = SpeakerFactory(user=user)
    question = QuestionFactory(event=profile.event, target="speaker")
    AnswerFactory(question=question, speaker=profile, submission=None)


def _submission_answer(user):
    sub = SubmissionFactory()
    sub.speakers.add(SpeakerFactory(user=user, event=sub.event))
    AnswerFactory(submission=sub, question=QuestionFactory(event=sub.event))


@pytest.mark.django_db
def test_U192_BB_06(spies):
    delete = spies[0]
    user = UserFactory()
    shred_user(user)
    assert not User.objects.filter(pk=user.pk).exists()
    assert delete.call_count == 0


@pytest.mark.django_db
def test_U192_BB_07(spies):
    delete, delete_files, _ = spies
    user = UserFactory()
    answer = _review_answer(user)
    profile = SpeakerFactory(user=user)
    fb = FeedbackFactory(talk=SubmissionFactory(event=profile.event), speaker=profile)
    shred_user(user)
    delete.assert_called_once()
    assert delete.call_args.kwargs == {"skip_log": True}
    assert delete_files.called
    assert not Answer.objects.filter(pk=answer.pk).exists()
    assert not Feedback.objects.filter(pk=fb.pk).exists()
    assert not User.objects.filter(pk=user.pk).exists()
