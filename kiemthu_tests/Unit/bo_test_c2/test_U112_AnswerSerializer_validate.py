# U112 (AnswerSerializer.validate) — Bộ test Hộp trắng (C2)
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


def test_answer_serializer_validate_multiple_valid_options(monkeypatch):
    question = SimpleNamespace(
        variant=QuestionVariant.MULTIPLE, min_options=1, max_options=2
    )
    serializer = _make_answer_serializer(question)
    calls = []

    monkeypatch.setattr(
        question_serializers,
        "validate_option_count",
        lambda opts, min_o, max_o: calls.append((opts, min_o, max_o)),
    )

    data = {"question": question, "options": ["opt1"]}
    result = serializer.validate(data)

    assert result == data
    assert calls == [(["opt1"], 1, 2)]


def test_answer_serializer_validate_file_allowed_extension(monkeypatch):
    question = SimpleNamespace(
        variant=QuestionVariant.FILE, allowed_file_types=["pdf"]
    )
    serializer = _make_answer_serializer(question)

    monkeypatch.setattr(
        question_serializers,
        "resolve_file_types",
        lambda allowed: {"pdf": [".pdf"]},
    )

    data = {"question": question, "answer_file": SimpleNamespace(name="slides.PDF")}
    result = serializer.validate(data)

    assert result == data


def test_answer_serializer_validate_file_disallowed_extension_raises(monkeypatch):
    question = SimpleNamespace(
        variant=QuestionVariant.FILE, allowed_file_types=["pdf"]
    )
    serializer = _make_answer_serializer(question)

    monkeypatch.setattr(
        question_serializers,
        "resolve_file_types",
        lambda allowed: {"pdf": [".pdf"]},
    )

    with pytest.raises(exceptions.ValidationError) as exc_info:
        serializer.validate(
            {"question": question, "answer_file": SimpleNamespace(name="script.exe")}
        )

    assert "answer_file" in exc_info.value.detail
