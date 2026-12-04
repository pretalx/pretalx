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
@pytest.mark.parametrize(
    "count, min_opt, max_opt, valid, msg",
    [
        (3, 2, 4, True, None),
        (2, 2, 4, True, None),
        (4, 2, 4, True, None),
        (0, None, None, True, None),
        (1, 2, 4, False, "You selected 1 options."),
        (5, 2, 4, False, "You selected 5 options."),
    ],
    ids=[
        "U112-BB-01",
        "U112-BB-08",
        "U112-BB-09",
        "U112-BB-10",
        "U112-BB-11",
        "U112-BB-12",
    ],
)
def test_answer_serializer_multiple_options(count, min_opt, max_opt, valid, msg):
    event = EventFactory()
    q = QuestionFactory(
        event=event,
        variant=QuestionVariant.MULTIPLE,
        min_options=min_opt,
        max_options=max_opt,
    )
    opts = [AnswerOptionFactory(question=q) for _ in range(5)]
    ser = AnswerSerializer()
    data = {"question": q, "options": opts[:count]}
    if valid:
        assert ser.validate(data) == data
    else:
        with pytest.raises(exceptions.ValidationError) as exc:
            ser.validate(data)
        assert msg in str(exc.value.detail["options"])


@pytest.mark.django_db
def test_U112_BB_02():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE, allowed_file_types=["image/*"])
    ans = Answer(question=q)
    ser = AnswerSerializer(instance=ans, partial=True)
    data = {"answer_file": SimpleUploadedFile("photo.JPG", b"data")}
    assert ser.validate(data) == data


@pytest.mark.django_db
def test_U112_BB_03():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, min_options=None, max_options=None)
    opts = [AnswerOptionFactory(question=q) for _ in range(5)]
    ser = AnswerSerializer()
    data = {"question": q, "options": opts}
    assert ser.validate(data) == data


@pytest.mark.django_db
def test_U112_BB_04():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.MULTIPLE, min_options=3, max_options=None)
    o1 = AnswerOptionFactory(question=q)
    o2 = AnswerOptionFactory(question=q)
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError) as exc:
        ser.validate({"question": q, "options": [o1, o1, o2]})
    assert "options" in exc.value.detail


@pytest.mark.django_db
@pytest.mark.parametrize(
    "allowed, filename, expected_msg",
    [
        (
            ["image/*"],
            "virus.exe",
            "This file type is not allowed for this question, it has to be one of: .png, .jpg, .jpeg, .gif, .webp",
        ),
        (None, "README", "This file type is not allowed for this question"),
    ],
    ids=["U112-BB-05", "U112-BB-06"],
)
def test_answer_serializer_file_invalid(allowed, filename, expected_msg):
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE)
    q.allowed_file_types = allowed
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError) as exc:
        ser.validate({"question": q, "answer_file": SimpleUploadedFile(filename, b"x")})
    assert expected_msg in str(exc.value.detail["answer_file"])


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt",
    strict=True,
)
def test_U112_BB_07():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE, allowed_file_types=["foo/bar"])
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError):
        ser.validate({"question": q, "answer_file": SimpleUploadedFile("a.pdf", b"x")})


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
