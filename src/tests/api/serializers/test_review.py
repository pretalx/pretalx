# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from django_scopes import scope
from rest_framework.exceptions import ValidationError

from pretalx.api.serializers.review import (
    ReviewerSerializer,
    ReviewScoreCategorySerializer,
    ReviewScoreSerializer,
    ReviewSerializer,
    ReviewWriteSerializer,
)
from tests.factories import (
    AnswerFactory,
    EventFactory,
    ReviewFactory,
    ReviewScoreCategoryFactory,
    ReviewScoreFactory,
    SpeakerFactory,
    SubmissionFactory,
    TrackFactory,
    UserFactory,
)
from tests.utils import make_api_request, make_orga_user

pytestmark = [pytest.mark.unit, pytest.mark.django_db]


def test_review_score_category_serializer_fields():
    category = ReviewScoreCategoryFactory()
    track = TrackFactory(event=category.event)
    TrackFactory(event=category.event)
    category.limit_tracks.add(track)
    request = make_api_request(category.event)

    serializer = ReviewScoreCategorySerializer(category, context={"request": request})
    data = serializer.data

    assert set(data.keys()) == {
        "id",
        "name",
        "weight",
        "required",
        "active",
        "limit_tracks",
        "is_independent",
    }
    assert data["id"] == category.pk
    assert data["weight"] == "1.0"
    assert data["required"] is False
    assert data["active"] is True
    assert data["is_independent"] is False
    assert data["limit_tracks"] == [track.pk]


def test_review_score_serializer_fields():
    score = ReviewScoreFactory(label="Good")
    request = make_api_request(score.category.event)

    serializer = ReviewScoreSerializer(score, context={"request": request})
    data = serializer.data

    assert set(data.keys()) == {"id", "category", "value", "label"}
    assert data["id"] == score.pk
    assert data["category"] == score.category.pk
    assert data["value"] == f"{score.value:.2f}"
    assert data["label"] == "Good"


def test_reviewer_serializer_fields():
    user = UserFactory()
    request = make_api_request(event=None, user=user)

    serializer = ReviewerSerializer(user, context={"request": request})
    data = serializer.data

    assert set(data.keys()) == {"code", "name", "email"}
    assert data["code"] == user.code
    assert data["name"] == user.name
    assert data["email"] == user.email


def test_review_write_serializer_init_without_event():
    request = make_api_request(event=None)
    serializer = ReviewWriteSerializer(context={"request": request})

    assert serializer.fields["answers"].read_only is True
    assert serializer.fields["score"].read_only is True


@pytest.mark.parametrize(
    ("text_mandatory", "score_mandatory"),
    ((True, False), (False, True), (True, True), (False, False)),
    ids=[
        "text_mandatory_only",
        "score_mandatory_only",
        "both_mandatory",
        "neither_mandatory",
    ],
)
def test_review_write_serializer_init_mandatory_settings(
    text_mandatory, score_mandatory
):
    event = EventFactory(
        review_settings={
            "text_mandatory": text_mandatory,
            "score_mandatory": score_mandatory,
        }
    )
    request = make_api_request(event)

    serializer = ReviewWriteSerializer(context={"request": request})

    assert serializer.fields["text"].required is text_mandatory
    assert serializer.fields["scores"].required is score_mandatory


def test_review_write_serializer_init_submissions_context():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    request = make_api_request(event)
    submissions_qs = event.submissions.all()
    serializer = ReviewWriteSerializer(
        context={"request": request, "submissions": submissions_qs}
    )

    assert list(serializer.fields["submission"].queryset) == [submission]


def test_review_write_serializer_init_scores_queryset_filtered_by_event():
    event = EventFactory()
    category = ReviewScoreCategoryFactory(event=event)
    score = ReviewScoreFactory(category=category)
    other_category = ReviewScoreCategoryFactory(event=EventFactory())
    other_score = ReviewScoreFactory(category=other_category)
    request = make_api_request(event)
    serializer = ReviewWriteSerializer(context={"request": request})

    scores_qs = serializer.fields["scores"].child_relation.queryset
    assert score in scores_qs
    assert other_score not in scores_qs
    assert set(scores_qs.values_list("category__event", flat=True)) == {event.pk}


def test_review_write_serializer_validate_scores_requires_unique_categories():
    category_a = ReviewScoreCategoryFactory()
    category_b = ReviewScoreCategoryFactory(event=category_a.event)
    score_a = ReviewScoreFactory(category=category_a, value=1)
    score_a2 = ReviewScoreFactory(category=category_a, value=2)
    score_b = ReviewScoreFactory(category=category_b)
    request = make_api_request(category_a.event)
    serializer = ReviewWriteSerializer(context={"request": request})

    assert serializer.validate_scores([score_a, score_b]) == [score_a, score_b]
    with pytest.raises(DjangoValidationError, match="one score per category"):
        serializer.validate_scores([score_a, score_a2])


def test_review_write_serializer_validate_submission_rejects_already_reviewed():
    event = EventFactory()
    review = ReviewFactory(
        submission__event=event, user=make_orga_user(event, is_reviewer=True)
    )
    unreviewed = SubmissionFactory(event=event)
    request = make_api_request(event, user=review.user)
    serializer = ReviewWriteSerializer(context={"request": request})

    assert serializer.validate_submission(unreviewed) == unreviewed
    with pytest.raises(ValidationError, match="already reviewed"):
        serializer.validate_submission(review.submission)


def test_review_write_serializer_create_sets_user():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    user = make_orga_user(event, is_reviewer=True)
    request = make_api_request(event, user=user)

    serializer = ReviewWriteSerializer(
        data={"submission": submission.code, "text": "Great talk"},
        context={"request": request, "submissions": event.submissions.all()},
    )
    assert serializer.is_valid(), serializer.errors
    review = serializer.save()

    assert review.user == user
    assert review.submission == submission
    assert review.text == "Great talk"
    assert list(review.scores.all()) == []


def test_review_write_serializer_create_concurrent_duplicate_raises_validation_error():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    user = make_orga_user(event, is_reviewer=True)
    request = make_api_request(event, user=user)
    serializer = ReviewWriteSerializer(
        data={"submission": submission.code, "text": "Second save"},
        context={"request": request, "submissions": event.submissions.all()},
    )
    assert serializer.is_valid(), serializer.errors
    concurrent_review = ReviewFactory(
        submission=submission, user=user, text="First save"
    )

    with pytest.raises(ValidationError, match="already reviewed"):
        serializer.save()

    concurrent_review.refresh_from_db()
    assert concurrent_review.text == "First save"
    assert list(submission.reviews.all()) == [concurrent_review]


def test_review_write_serializer_create_with_scores():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    category = ReviewScoreCategoryFactory(event=event)
    score = ReviewScoreFactory(category=category)
    user = make_orga_user(event, is_reviewer=True)
    request = make_api_request(event, user=user)

    serializer = ReviewWriteSerializer(
        data={"submission": submission.code, "text": "Nice", "scores": [score.pk]},
        context={"request": request, "submissions": event.submissions.all()},
    )
    assert serializer.is_valid(), serializer.errors
    review = serializer.save()
    assert list(review.scores.all()) == [score]


def test_review_write_serializer_update_sets_user():
    review = ReviewFactory()
    user = UserFactory()
    request = make_api_request(review.submission.event, user=user)

    serializer = ReviewWriteSerializer(
        instance=review,
        data={"text": "Updated text"},
        partial=True,
        context={"request": request},
    )
    assert serializer.is_valid(), serializer.errors
    updated = serializer.save()

    assert updated.user == user
    assert updated.text == "Updated text"


def test_review_write_serializer_update_does_not_rebind_answers():
    review = ReviewFactory()
    event = review.submission.event
    other_review = ReviewFactory(submission=review.submission)
    reviewer_answer = AnswerFactory(
        question__event=event,
        question__target="reviewer",
        submission=other_review.submission,
        review=other_review,
    )
    speaker_answer = AnswerFactory(
        question__event=event,
        question__target="speaker",
        submission=None,
        speaker=SpeakerFactory(event=event),
    )
    request = make_api_request(event, user=review.user)

    with scope(event=event):
        serializer = ReviewWriteSerializer(
            instance=review,
            data={"answers": [reviewer_answer.pk, speaker_answer.pk]},
            partial=True,
            context={"request": request},
        )
        assert serializer.is_valid(), serializer.errors
        serializer.save()

    reviewer_answer.refresh_from_db()
    speaker_answer.refresh_from_db()
    assert reviewer_answer.review_id == other_review.pk
    assert speaker_answer.review_id is None


def test_review_write_serializer_update_with_scores():
    review = ReviewFactory()
    category = ReviewScoreCategoryFactory(event=review.submission.event)
    score = ReviewScoreFactory(category=category)
    request = make_api_request(review.submission.event, user=review.user)

    serializer = ReviewWriteSerializer(context={"request": request})
    updated = serializer.update(review, {"text": "Updated", "scores": [score]})
    assert list(updated.scores.all()) == [score]


def test_review_serializer_fields():
    review = ReviewFactory()
    user = make_orga_user(review.submission.event)
    request = make_api_request(review.submission.event, user=user)
    serializer = ReviewSerializer(review, context={"request": request})
    data = serializer.data

    assert set(data.keys()) == {
        "id",
        "submission",
        "text",
        "score",
        "scores",
        "answers",
        "user",
    }
    assert data["id"] == review.pk
    assert data["submission"] == review.submission.code
    assert data["user"] == review.user.code


def test_review_serializer_hides_user_without_list_reviewers_permission():
    review = ReviewFactory()
    request = make_api_request(review.submission.event, user=UserFactory())
    serializer = ReviewSerializer(review, context={"request": request})
    data = serializer.data

    assert "user" not in data
