"""V2-015 (AnswerCreateSerializer.validate) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-015 (AnswerCreateSerializer.validate) — Bộ test Biên & Cận biên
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


def test_V2_015_BB_08_options_len_0_invalid():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    data = {"question": q, "options": [], "submission": SimpleNamespace(pk=10)}
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate(data)
    assert "options" in exc.value.detail


def test_V2_015_BB_09_options_len_1_min_valid():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    data = {
        "question": q,
        "options": [SimpleNamespace(pk=10, question_id=1)],
        "submission": SimpleNamespace(pk=10),
    }
    assert s.validate(data) is data


def test_V2_015_BB_10_options_len_2_valid():
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.SUBMISSION)
    data = {
        "question": q,
        "options": [
            SimpleNamespace(pk=10, question_id=1),
            SimpleNamespace(pk=11, question_id=1),
        ],
        "submission": SimpleNamespace(pk=10),
    }
    assert s.validate(data) is data
