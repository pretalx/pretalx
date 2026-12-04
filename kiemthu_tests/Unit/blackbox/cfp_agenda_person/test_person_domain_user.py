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


@pytest.mark.django_db
def test_U192_BB_01(spies):
    delete, delete_files, signal = spies
    user = UserFactory()
    answers = [_review_answer(user), _review_answer(user)]
    user.log_action("pretalx.user.test")
    other_log = ActivityLog.objects.create(
        person=user, content_object=UserFactory(), action_type="x"
    )
    profile = SpeakerFactory(user=user)
    fb = FeedbackFactory(talk=SubmissionFactory(event=profile.event), speaker=profile)
    shred_user(user)
    assert delete.call_count == 2
    assert all(c.kwargs == {"skip_log": True} for c in delete.call_args_list)
    assert delete_files.call_count >= 2
    assert not Answer.objects.filter(pk__in=[a.pk for a in answers]).exists()
    assert not user.logged_actions().exists()
    other_log.refresh_from_db()
    assert other_log.person is None
    assert not Feedback.objects.filter(pk=fb.pk).exists()
    signal.assert_called_once_with(None, user=user, db_delete=True)
    assert not User.objects.filter(pk=user.pk).exists()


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
@pytest.mark.parametrize(
    "setup",
    [_speaker_submission, _team, _speaker_answer, _submission_answer],
    ids=["U192-BB-02", "U192-BB-03", "U192-BB-04", "U192-BB-05"],
)
def test_shred_user_refuses(setup):
    user = UserFactory(email="refuse@x.org")
    setup(user)
    with pytest.raises(UserDeletionError) as exc:
        shred_user(user)
    if setup is _speaker_submission:
        assert str(exc.value) == (
            "Cannot delete user <refuse@x.org> because they have submissions, "
            "answers, or teams. Please deactivate this user instead."
        )
    assert User.objects.filter(pk=user.pk).exists()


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
