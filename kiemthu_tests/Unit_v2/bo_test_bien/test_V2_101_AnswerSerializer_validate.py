"""V2-101 (AnswerSerializer.validate) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: data['options'] – số phần tử khác nhau (len(set)) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U112 (AnswerSerializer.validate) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('count, min_opt, max_opt, valid, msg', [(2, 2, 4, True, None), (4, 2, 4, True, None), (0, None, None, True, None), (1, 2, 4, False, 'You selected 1 options.'), (5, 2, 4, False, 'You selected 5 options.')], ids=['U112-BB-08', 'U112-BB-09', 'U112-BB-10', 'U112-BB-11', 'U112-BB-12'])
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
