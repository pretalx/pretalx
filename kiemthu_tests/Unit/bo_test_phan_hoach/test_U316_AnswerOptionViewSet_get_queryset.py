# U316 (AnswerOptionViewSet.get_queryset) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.http import Http404
from rest_framework import exceptions
from pretalx.api.serializers.question import AnswerOptionCreateSerializer
from pretalx.api.views.question import (
    AnswerOptionViewSet,
    AnswerViewSet,
    QuestionViewSet,
)
from pretalx.submission.icons import PLATFORM_ICONS
from pretalx.submission.models import QuestionTarget, QuestionVariant
from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SpeakerFactory,
    SubmissionFactory,
    UserFactory,
)
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U316_BB_01():
    event = EventFactory()
    other = EventFactory()
    q_choice = QuestionFactory(event=event, variant=QuestionVariant.CHOICES)
    o1 = AnswerOptionFactory(question=q_choice)
    o2 = AnswerOptionFactory(question=q_choice)
    q_other = QuestionFactory(event=other, variant=QuestionVariant.CHOICES)
    AnswerOptionFactory(question=q_other)
    req = make_api_request(event=event, user=make_orga_user(event=event))
    qs = make_view(AnswerOptionViewSet, req).get_queryset()
    assert set(qs) == {o1, o2}


@pytest.mark.django_db
def test_U316_BB_02():
    event = EventFactory()
    q_multi = QuestionFactory(event=event, variant=QuestionVariant.MULTIPLE)
    o1 = AnswerOptionFactory(question=q_multi)
    req = make_api_request(
        event=event,
        user=make_orga_user(event=event),
        path="/?expand=question.tracks,question.submission_types",
    )
    qs = make_view(AnswerOptionViewSet, req).get_queryset()
    assert list(qs) == [o1]
    assert "question__tracks" in qs._prefetch_related_lookups
    assert "question__submission_types" in qs._prefetch_related_lookups


@pytest.mark.django_db
def test_U316_BB_03():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, is_public=False)
    AnswerOptionFactory(question=q)
    req = make_api_request(event=event, user=UserFactory())
    assert make_view(AnswerOptionViewSet, req).get_queryset().count() == 0


@pytest.mark.django_db
def test_U316_BB_04():
    event = EventFactory()
    q_text = QuestionFactory(event=event, variant=QuestionVariant.TEXT)
    AnswerOptionFactory(question=q_text)
    req = make_api_request(event=event, user=make_orga_user(event=event))
    assert make_view(AnswerOptionViewSet, req).get_queryset().count() == 0
