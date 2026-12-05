"""V2-018 (Answer.answer_string) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: options (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U068 (Answer.answer_string) — Bộ test Biên & Cận biên


import datetime as dt


import zoneinfo


import pytest


from django.conf import settings


from django.utils import translation


from django.utils.formats import date_format


from pretalx.submission.models.question import Answer


from tests.factories import AnswerFactory, AnswerOptionFactory, EventFactory, QuestionFactory


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


BERLIN = zoneinfo.ZoneInfo("Europe/Berlin")


@pytest.fixture
def make_answer(db):
    event = EventFactory(timezone="Europe/Berlin")

    def _make(variant, **kwargs):
        return Answer(question=QuestionFactory(event=event, variant=variant), **kwargs)

    return _make


@pytest.mark.parametrize('variant, labels, expected', [('choices', [], ''), ('multiple_choice', ['Red', 'Blue'], 'Red, Blue')], ids=['U068-BB-14', 'U068-BB-15'])
def test_answer_string_options(db, variant, labels, expected):
    question = QuestionFactory(variant=variant)
    answer = AnswerFactory(question=question, answer="")
    for label in labels:
        answer.options.add(AnswerOptionFactory(question=question, answer=label))
    assert answer.answer_string == expected
