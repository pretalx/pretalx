"""V2-015 (AnswerCreateSerializer.validate) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`), `question.variant`, trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`), các trường target khác `question.target` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-015 (AnswerCreateSerializer.validate) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest
from rest_framework import exceptions

from pretalx.api.serializers.question import AnswerCreateSerializer, AnswerSerializer
from pretalx.submission.models import QuestionTarget, QuestionVariant

pytestmark = pytest.mark.unit


class _StubSerializer(AnswerCreateSerializer):
    def __init__(self):
        self.fields = {
            "submission": SimpleNamespace(source="submission"),
            "person": SimpleNamespace(source="speaker"),
            "review": SimpleNamespace(source="review"),
        }

    def get_with_fallback(self, data, key):
        return data.get(key)


@pytest.fixture(autouse=True)
def _stub_super_validate(monkeypatch):
    monkeypatch.setattr(AnswerSerializer, "validate", lambda self, data: data)


def test_V2_015_BB_01_non_choice_submission_valid():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.SUBMISSION)
    data = {"question": q, "submission": SimpleNamespace(pk=10)}
    assert s.validate(data) is data


def test_V2_015_BB_02_choices_speaker_valid():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SPEAKER)
    opt = SimpleNamespace(pk=10, question_id=1)
    data = {"question": q, "options": [opt], "speaker": SimpleNamespace(pk=5)}
    assert s.validate(data) is data


def test_V2_015_BB_03_multiple_reviewer_valid():
    s = _StubSerializer()
    q = SimpleNamespace(pk=2, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.REVIEWER)
    opts = [SimpleNamespace(pk=20, question_id=2), SimpleNamespace(pk=21, question_id=2)]
    data = {"question": q, "options": opts, "review": SimpleNamespace(pk=7)}
    assert s.validate(data) is data


def test_V2_015_BB_04_choices_missing_options():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    data = {"question": q, "options": [], "submission": SimpleNamespace(pk=10)}
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate(data)
    assert "options" in exc.value.detail
    assert "required for choice or multiple-choice question" in str(exc.value.detail["options"])


def test_V2_015_BB_05_multiple_option_wrong_question():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.SUBMISSION)
    opt_wrong = SimpleNamespace(pk=99, question_id=2)
    data = {"question": q, "options": [opt_wrong], "submission": SimpleNamespace(pk=10)}
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate(data)
    assert "Option 99 does not belong to question 1." in str(exc.value.detail["options"])


def test_V2_015_BB_06_missing_required_target_field():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.SUBMISSION)
    data = {"question": q}
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate(data)
    assert "This field is required for submission questions." in str(exc.value.detail["submission"])


def test_V2_015_BB_07_extra_other_target_field_set():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.SUBMISSION)
    data = {"question": q, "submission": SimpleNamespace(pk=10), "speaker": SimpleNamespace(pk=5)}
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate(data)
    assert "Cannot set person for submission question." in str(exc.value.detail["person"])
