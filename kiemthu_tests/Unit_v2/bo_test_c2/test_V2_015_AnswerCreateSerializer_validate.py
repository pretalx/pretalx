# V2-015 (AnswerCreateSerializer.validate) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from rest_framework import exceptions

from pretalx.api.serializers.question import AnswerCreateSerializer, AnswerSerializer
from pretalx.submission.models import QuestionTarget, QuestionVariant

pytestmark = pytest.mark.unit


class _StubSerializer(AnswerCreateSerializer):
    def __init__(self, input_fields=None):
        if input_fields is not None:
            self._INPUT_FIELDS = input_fields
        self.fields = {
            "submission": SimpleNamespace(source="submission"),
            "person": SimpleNamespace(source="speaker"),
            "review": SimpleNamespace(source="review"),
        }

    def get_with_fallback(self, data, key):
        return data.get(key)


@pytest.fixture(autouse=True)
def _stub_super_validate(monkeypatch):
    monkeypatch.setattr(AnswerSerializer, "validate", lambda self, data: {"validated": data})


def test_c2_L358_true_L360_true_missing_options():
    """Phủ nhánh: L358->L359 (Đúng), L360->L361 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q, "options": None, "submission": object()})
    assert "options" in exc.value.detail


def test_c2_L358_true_L360_false_L366_loop_L367_true():
    """Phủ nhánh: L358->L359 (Đúng), L360->L366 (Sai), L366->L367 (lặp), L367->L368 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.SUBMISSION)
    opts = [
        SimpleNamespace(pk=10, question_id=1),
        SimpleNamespace(pk=11, question_id=99),
    ]
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q, "options": opts, "submission": object()})
    assert "Option 11 does not belong to question 1." in str(exc.value.detail["options"])


def test_c2_L358_true_L366_exit_L376_false_L380_loop_and_exit():
    """Phủ nhánh: L366->L374 (thoát vòng lặp), L367->L366 (Sai), L376->L380 (Sai),
    L380->L381 (lặp), L380->L388 (thoát vòng lặp), L381->L382 (Đúng), L381->L383 (Sai), L383->L380 (Sai)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    data = {
        "question": q,
        "options": [SimpleNamespace(pk=10, question_id=1)],
        "submission": object(),
    }
    res = s.validate(data)
    assert res == {"validated": data}


def test_c2_L358_false_L376_true_missing_required_target():
    """Phủ nhánh: L358->L374 (Sai), L376->L377 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.SPEAKER)
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q})
    assert "person" in exc.value.detail


def test_c2_L358_false_L383_true_other_target_set():
    """Phủ nhánh: L358->L374 (Sai), L376->L380 (Sai), L381->L383 (Sai), L383->L384 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.REVIEWER)
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q, "review": object(), "submission": object()})
    assert "submission" in exc.value.detail
