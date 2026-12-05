# U258 (AnswerCreateSerializer.__init__) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework import exceptions
from pretalx.api.serializers.question import AnswerCreateSerializer, AnswerSerializer
from pretalx.submission.models import Answer, AnswerOption, QuestionTarget, QuestionVariant
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SubmissionFactory,
    UserFactory,
)
from tests.utils import make_api_request, make_orga_user


@pytest.mark.django_db
def test_U258_BB_01():
    event = EventFactory()
    other = EventFactory()
    q1 = QuestionFactory(event=event, variant=QuestionVariant.CHOICES)
    q2 = QuestionFactory(event=other, variant=QuestionVariant.CHOICES)
    o1 = AnswerOptionFactory(question=q1)
    s1 = SubmissionFactory(event=event)
    r1 = ReviewFactory(submission=s1)
    orga = make_orga_user(event=event)
    ser = AnswerCreateSerializer(context={"request": make_api_request(event=event, user=orga)})
    q_pks = set(ser.fields["question"].queryset.values_list("pk", flat=True))
    assert q1.pk in q_pks and q2.pk not in q_pks
    assert list(ser.fields["submission"].queryset) == [s1]
    assert list(ser.fields["review"].queryset) == [r1]
    assert list(ser.fields["options"].child_relation.queryset) == [o1]


@pytest.mark.django_db
def test_U258_BB_02():
    event = EventFactory()
    q_pub = QuestionFactory(event=event, target=QuestionTarget.SUBMISSION, is_public=True)
    q_priv = QuestionFactory(event=event, target=QuestionTarget.REVIEWER, is_public=False)
    user = UserFactory()
    ser = AnswerCreateSerializer(context={"request": make_api_request(event=event, user=user)})
    q_pks = set(ser.fields["question"].queryset.values_list("pk", flat=True))
    assert q_pub.pk in q_pks
    assert q_priv.pk not in q_pks


def test_U258_BB_03():
    ser = AnswerCreateSerializer()
    assert ser.fields["question"].queryset.count() == 0
    assert ser.fields["submission"].queryset.count() == 0


def test_U258_BB_04():
    ser = AnswerCreateSerializer(context={"request": make_api_request(event=None)})
    assert ser.fields["question"].queryset.count() == 0
    assert ser.fields["options"].child_relation.queryset.model is AnswerOption
