# U258 (AnswerCreateSerializer.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import exceptions
from pretalx.api.serializers import question as question_serializers
from pretalx.submission.models import QuestionVariant


pytestmark = pytest.mark.unit

def _make_answer_serializer(question):
    serializer = question_serializers.AnswerSerializer()
    serializer.get_with_fallback = lambda data, field: (
        question if field == "question" else data.get(field)
    )
    return serializer


@pytest.mark.parametrize(
    "context",
    (
        {},
        {
            "request": SimpleNamespace(
                event=None,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        },
    ),
)
def test_answer_create_serializer_init_returns_early_without_event(context):
    serializer = question_serializers.AnswerCreateSerializer(context=context)

    assert list(serializer.fields["question"].queryset) == []
    assert list(serializer.fields["submission"].queryset) == []


def test_answer_create_serializer_init_populates_querysets_with_event(monkeypatch):
    user = SimpleNamespace(pk=1)
    event = SimpleNamespace(
        submissions=SimpleNamespace(all=lambda: ["sub1"]),
        reviews=SimpleNamespace(all=lambda: ["rev1"]),
    )
    request = SimpleNamespace(
        event=event,
        user=user,
        query_params=SimpleNamespace(getlist=lambda *args: []),
    )

    monkeypatch.setattr(
        question_serializers,
        "questions_for_user",
        lambda ev, u: ["q1"] if ev is event and u is user else [],
    )
    monkeypatch.setattr(
        question_serializers,
        "submitters_for_event",
        lambda ev, include_bare=False: ["spk1"] if ev is event and include_bare else [],
    )
    monkeypatch.setattr(
        question_serializers.AnswerOption.objects,
        "filter",
        lambda **kwargs: ["opt1"] if kwargs == {"question__event": event} else [],
    )

    serializer = question_serializers.AnswerCreateSerializer(
        context={"request": request}
    )

    assert serializer.fields["question"].queryset == ["q1"]
    assert serializer.fields["submission"].queryset == ["sub1"]
    assert serializer.fields["person"].queryset == ["spk1"]
    assert serializer.fields["review"].queryset == ["rev1"]
    assert serializer.fields["options"].child_relation.queryset == ["opt1"]
