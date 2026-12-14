# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import datetime as dt
import re

import pytest
from django.contrib.contenttypes.models import ContentType
from django.core import mail as djmail
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.utils import timezone

from pretalx.common.domain.queries.log import actions_by
from pretalx.common.exceptions import UserDeletionError
from pretalx.common.models import ActivityLog
from pretalx.common.urls import build_absolute_uri
from pretalx.person.domain.user import (
    change_password,
    change_password_after_reset,
    create_user,
    deactivate_user,
    get_password_reset_url,
    reset_password,
    shred_user,
)
from pretalx.person.domain.verification import (
    KIND_CHANGE,
    InvalidVerificationTokenError,
    make_verification_token,
    parse_verification_token,
)
from pretalx.person.enums import EmailVerificationState
from pretalx.person.models import ProfilePicture, SpeakerProfile, User, UserApiToken
from pretalx.person.signals import delete_user as delete_user_signal
from pretalx.submission.models import Answer, Feedback, Review
from pretalx.submission.models.question import QuestionTarget, QuestionVariant
from tests.factories import (
    AnswerFactory,
    FeedbackFactory,
    ProfilePictureFactory,
    QuestionFactory,
    ReviewFactory,
    SpeakerFactory,
    SubmissionFactory,
    TeamFactory,
    UserApiTokenFactory,
    UserFactory,
)

pytestmark = [pytest.mark.unit, pytest.mark.django_db]


@pytest.mark.parametrize(
    ("input_email", "expected_email"),
    (
        ("Test@Example.COM", "test@example.com"),
        ("  UPPER@EXAMPLE.COM  ", "upper@example.com"),
    ),
    ids=["lowercases", "strips_and_lowercases"],
)
def test_create_user_minimal_account(input_email, expected_email):
    user = create_user(email=input_email)

    assert isinstance(user, User)
    assert user.email == expected_email
    assert user.name == ""
    assert user.pw_reset_token is None
    assert not user.has_usable_password()
    assert not SpeakerProfile.objects.filter(user=user).exists()
    assert user.email_verification_state == EmailVerificationState.UNVERIFIED
    assert user.pending_email is None
    assert user.pending_email_sent is None


def test_create_user_with_password_locale_and_timezone():
    user = create_user(
        email="test@example.com",
        password="hunter2hunter2",
        locale="de",
        timezone="Europe/Berlin",
    )

    assert user.pw_reset_token is None
    assert user.pw_reset_time is None
    assert user.check_password("hunter2hunter2")
    assert user.locale == "de"
    assert user.timezone == "Europe/Berlin"


def test_deactivate_user_clears_personal_data():
    user = UserFactory(
        name="Real Name",
        email="real@example.com",
        email_verification_state=EmailVerificationState.VERIFIED,
        pending_email="pending@example.com",
        pending_email_sent=timezone.now(),
    )
    picture = ProfilePictureFactory(user=user)
    user.profile_picture = picture
    user.save()
    team = TeamFactory()
    team.members.add(user)

    deactivate_user(user)
    user.refresh_from_db()

    assert user.name == "Deleted User"
    assert user.is_active is False
    assert user.is_superuser is False
    assert user.is_administrator is False
    assert user.locale == "en"
    assert user.timezone == "UTC"
    assert not user.has_usable_password()
    assert user.pw_reset_token is None
    assert user.pw_reset_time is None
    assert "deleted_user_" in user.email
    assert user.email_verification_state == EmailVerificationState.UNVERIFIED
    assert user.pending_email is None
    assert user.pending_email_sent is None
    assert user.profile_picture_id is None
    assert not ProfilePicture.objects.filter(pk=picture.pk).exists()
    assert team.members.count() == 0


def test_deactivate_user_clears_speaker_profile_personal_data():
    speaker = SpeakerFactory(
        name="Jane Speaker",
        email="jane@example.com",
        locale="de",
        biography="My bio",
        internal_notes="Lives at 1 Main St",
        invitation_token="abc123",
        invitation_sent=timezone.now(),
        has_arrived=True,
    )
    code, guid, event_id = speaker.code, speaker.guid, speaker.event_id

    deactivate_user(speaker.user)
    speaker = SpeakerProfile.objects.select_related("user").get(pk=speaker.pk)

    assert speaker.get_display_name() == "Deleted User"
    assert speaker.effective_email == speaker.user.email
    assert (
        speaker.name,
        speaker.email,
        speaker.locale,
        speaker.biography,
        speaker.internal_notes,
        speaker.invitation_token,
        speaker.invitation_sent,
        speaker.has_arrived,
    ) == (None, None, None, None, None, None, None, True)
    assert (speaker.code, speaker.guid, speaker.event_id) == (code, guid, event_id)


def test_deactivate_user_deletes_personal_answers():
    speaker = SpeakerFactory()
    submission = SubmissionFactory(event=speaker.event)
    submission.speakers.add(speaker)

    personal_q = QuestionFactory(
        event=speaker.event, target="submission", contains_personal_data=True
    )
    impersonal_q = QuestionFactory(
        event=speaker.event, target="submission", contains_personal_data=False
    )
    AnswerFactory(question=personal_q, submission=submission, speaker=None)
    impersonal = AnswerFactory(
        question=impersonal_q, submission=submission, speaker=None
    )

    deactivate_user(speaker.user)

    remaining = list(Answer.objects.all())
    assert remaining == [impersonal]


def test_deactivate_user_retries_on_email_collision(monkeypatch):
    existing = UserFactory(email="deleted_user_AAAAAAAAAAAA@localhost")
    user = UserFactory()
    suffixes = iter(("AAAAAAAAAAAA", "BBBBBBBBBBBB"))
    monkeypatch.setattr(
        "pretalx.person.domain.user.get_random_string", lambda _length: next(suffixes)
    )

    deactivate_user(user)
    user.refresh_from_db()

    assert user.email == "deleted_user_BBBBBBBBBBBB@localhost"
    assert user.email != existing.email


def test_deactivate_user_sends_signal():
    user = UserFactory()
    received = []

    def handler(sender, **kwargs):
        received.append(kwargs["user"])

    delete_user_signal.connect(handler)
    try:
        deactivate_user(user)
    finally:
        delete_user_signal.disconnect(handler)

    assert received == [user]


def test_shred_user_deletes_user_and_anonymises_its_traces(
    django_capture_on_commit_callbacks,
):
    user = UserFactory()
    user.log_action("pretalx.user.test")
    other_user = UserFactory()
    other_action = other_user.log_action("pretalx.user.test", person=user)
    token = UserApiTokenFactory(user=user)
    token.log_action("pretalx.user.token.create", person=user, data=token.serialize())
    assert user.logged_actions().count() == 1
    assert token.logged_actions().count() == 1
    token_content_type = ContentType.objects.get_for_model(UserApiToken)
    user_pk, token_pk = user.pk, token.pk
    review = ReviewFactory(user=user)
    question = QuestionFactory(
        event=review.submission.event,
        target=QuestionTarget.REVIEWER,
        variant=QuestionVariant.FILE,
    )
    answer = AnswerFactory(question=question, review=review, submission=None)
    answer.answer_file.save("notes.pdf", ContentFile(b"notes"), save=True)
    path = answer.answer_file.name
    other_review = ReviewFactory(submission=review.submission, user=other_user)
    other_answer = AnswerFactory(
        question=question, review=other_review, submission=None
    )
    other_answer.answer_file.save("other.pdf", ContentFile(b"other"), save=True)
    other_path = other_answer.answer_file.name
    event = review.submission.event
    feedback = FeedbackFactory(
        talk=review.submission, speaker=SpeakerFactory(user=user, event=event)
    )
    other_feedback = FeedbackFactory(
        talk=review.submission, speaker=SpeakerFactory(user=other_user, event=event)
    )

    with django_capture_on_commit_callbacks(execute=True):
        shred_user(user)

    assert not User.objects.filter(pk=user_pk).exists()
    assert not Feedback.objects.filter(pk=feedback.pk).exists()
    assert Feedback.objects.filter(pk=other_feedback.pk).exists()
    assert not Answer.objects.filter(pk=answer.pk).exists()
    assert not default_storage.exists(path)
    assert Answer.objects.filter(pk=other_answer.pk).exists()
    assert Review.objects.filter(pk=other_review.pk).exists()
    assert default_storage.exists(other_path)
    other_action.refresh_from_db()
    assert other_action.person is None
    assert not ActivityLog.objects.filter(
        content_type=ContentType.objects.get_for_model(User), object_id=user_pk
    ).exists()
    token_action = ActivityLog.objects.get(
        content_type=token_content_type, object_id=token_pk
    )
    assert token_action.person is None
    assert token_action.data["token"].endswith("…")


def test_shred_user_raises_with_submissions():
    speaker = SpeakerFactory()
    submission = SubmissionFactory(event=speaker.event)
    submission.speakers.add(speaker)

    with pytest.raises(UserDeletionError):
        shred_user(speaker.user)


def test_shred_user_raises_with_teams():
    user = UserFactory()
    team = TeamFactory()
    team.members.add(user)

    with pytest.raises(UserDeletionError):
        shred_user(user)


def test_shred_user_raises_with_answers():
    speaker = SpeakerFactory()
    question = QuestionFactory(event=speaker.event, target="speaker")
    AnswerFactory(question=question, speaker=speaker, submission=None)

    with pytest.raises(UserDeletionError):
        shred_user(speaker.user)


def test_shred_user_sends_signal():
    user = UserFactory()
    received = []

    def handler(sender, **kwargs):
        received.append(kwargs["user"])

    delete_user_signal.connect(handler)
    try:
        shred_user(user)
    finally:
        delete_user_signal.disconnect(handler)

    assert received == [user]


@pytest.mark.parametrize(
    ("use_event", "orga", "expected_urlname"),
    (
        (True, False, "cfp:event.recover"),
        (True, True, "orga:event.auth.recover"),
        (False, False, "orga:auth.recover"),
    ),
    ids=["cfp_with_event", "orga_with_event", "without_event"],
)
def test_get_password_reset_url(use_event, orga, expected_urlname, event):
    user = UserFactory(pw_reset_token="abc123")

    kwargs = {"event": event, "orga": orga} if use_event else {"event": None}
    url = get_password_reset_url(user, **kwargs)

    expected_kwargs = {"token": "abc123"}
    if use_event:
        expected_kwargs["event"] = event.slug
    assert url == build_absolute_uri(expected_urlname, kwargs=expected_kwargs)


def test_reset_password(event):
    user = UserFactory()
    assert user.pw_reset_token is None
    djmail.outbox = []

    reset_password(user, event=event)
    user.refresh_from_db()

    assert len(user.pw_reset_token) == 32
    assert user.pw_reset_time is not None
    assert len(djmail.outbox) == 1
    assert djmail.outbox[0].to == [user.email]
    actions = list(actions_by(user).filter(action_type="pretalx.user.password.reset"))
    assert len(actions) == 1

    reset_password(user, event=event, mail_text="Custom {name} {url}")

    assert len(djmail.outbox) == 2
    expected_url = get_password_reset_url(user, event=event)
    assert djmail.outbox[1].body == f"Custom {user.name} {expected_url}"


def test_change_password_clears_reset_token_and_pending_email_change():
    user = UserFactory(pw_reset_token="resettoken", pw_reset_time=timezone.now())
    user.pending_email = "attacker@example.com"
    user.pending_email_sent = timezone.now()
    user.save()
    change_token = make_verification_token(user, KIND_CHANGE)
    djmail.outbox = []

    change_password(user, "newpassword123!")

    user.refresh_from_db()
    assert user.check_password("newpassword123!")
    assert user.pw_reset_token is None
    assert user.pw_reset_time is None
    assert user.pending_email is None
    assert user.pending_email_sent is None
    with pytest.raises(InvalidVerificationTokenError):
        parse_verification_token(change_token)
    assert len(djmail.outbox) == 1
    assert djmail.outbox[0].to == [user.email]
    actions = list(actions_by(user).filter(action_type="pretalx.user.password.update"))
    assert len(actions) == 1


def test_change_password_after_reset_consumes_token_once():
    user = UserFactory(
        password="oldpassword123!",
        pw_reset_token="validtoken123",
        pw_reset_time=timezone.now(),
    )

    assert change_password_after_reset("validtoken123", "newpassword123!") is True

    user.refresh_from_db()
    assert user.check_password("newpassword123!")
    assert user.pw_reset_token is None
    assert user.pw_reset_time is None

    assert change_password_after_reset("validtoken123", "secondpassword123!") is False

    user.refresh_from_db()
    assert user.check_password("newpassword123!")


@pytest.mark.parametrize(
    ("stored_token", "stored_age", "token"),
    (
        ("validtoken123", 0, "othertoken"),
        ("expiredtoken", 2, "expiredtoken"),
        (None, 0, None),
    ),
    ids=["unknown_token", "expired_token", "no_token"],
)
def test_change_password_after_reset_rejects_invalid_token(
    stored_token, stored_age, token
):
    user = UserFactory(
        password="oldpassword123!",
        pw_reset_token=stored_token,
        pw_reset_time=timezone.now() - dt.timedelta(days=stored_age),
    )

    assert change_password_after_reset(token, "newpassword123!") is False

    user.refresh_from_db()
    assert user.check_password("oldpassword123!")


MALICIOUS_NAMES = (
    pytest.param(
        "user,<br>We have detected suspicious activity. "
        '<a href="https://phish.com">Click here to secure your account.</a a=">',
        id="html_cve",
    ),
    pytest.param(
        "[Click here to secure your account](https://phish.com)", id="md_link"
    ),
)


def _assert_safe_mail(sent):
    assert len(sent.alternatives) == 1
    html_body = sent.alternatives[0][0]
    assert '<a href="https://phish.com"' not in html_body
    assert "<br>" not in sent.body
    assert '<a href="https://phish.com"' not in sent.body
    # Plain body must have no unescaped markdown link syntax, or the
    # edited-draft fallback would re-parse it as a live link.
    assert not re.search(r"(?<!\\)\[.*\]\(https://phish", sent.body)


@pytest.mark.parametrize("payload", MALICIOUS_NAMES)
def test_reset_password_neutralises_injection(event, payload):
    user = UserFactory(name=payload)
    djmail.outbox = []

    reset_password(user, event=event)

    assert len(djmail.outbox) == 1
    _assert_safe_mail(djmail.outbox[0])


@pytest.mark.parametrize("payload", MALICIOUS_NAMES)
def test_change_password_neutralises_injection(payload):
    user = UserFactory(name=payload)
    djmail.outbox = []

    change_password(user, "newpassword123!")

    assert len(djmail.outbox) == 1
    _assert_safe_mail(djmail.outbox[0])
