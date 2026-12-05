"""V2-018 (Answer.answer_string) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: options, question.variant, answer (text), boolean_answer, datetime answer có tz, answer_file (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U068 (Answer.answer_string) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "variant, kwargs, expected",
    [
        ("string", {"answer": "hello"}, "hello"),
        ("number", {"answer": None}, ""),
        ("boolean", {"answer": "True"}, "Yes"),
        ("boolean", {"answer": "False"}, "No"),
        ("boolean", {"answer": None}, ""),
        ("file", {}, ""),
        ("date", {"answer": "not-a-date"}, "not-a-date"),
    ],
    ids=["U068-BB-01", "U068-BB-02", "U068-BB-03", "U068-BB-04", "U068-BB-05", "U068-BB-10", "U068-BB-13"],
)
def test_answer_string_simple(make_answer, variant, kwargs, expected):
    with translation.override("en"):
        assert str(make_answer(variant, **kwargs).answer_string) == expected


def test_U068_BB_06(make_answer):
    with translation.override("en"):
        result = make_answer("date", answer="2026-03-05").answer_string
        assert result == date_format(dt.date(2026, 3, 5), "SHORT_DATE_FORMAT")


@pytest.mark.parametrize(
    "answer",
    ["2026-03-05T10:00:00+00:00", "2026-03-05T10:00:00"],
    ids=["U068-BB-07", "U068-BB-08"],
)
def test_answer_string_datetime(make_answer, answer):
    hour = 11 if "+" in answer else 10
    expected_dt = dt.datetime(2026, 3, 5, hour, 0, tzinfo=BERLIN)
    with translation.override("en"):
        result = make_answer("datetime", answer=answer).answer_string
        assert result == date_format(expected_dt, "SHORT_DATETIME_FORMAT")


def test_U068_BB_09(make_answer):
    answer = make_answer("file", answer_file="q/x.pdf")
    assert answer.answer_string == f"{settings.MEDIA_URL}q/x.pdf"


@pytest.mark.parametrize('variant, labels, expected', [('choices', ['Red'], 'Red')], ids=['U068-BB-11'])
def test_answer_string_options(db, variant, labels, expected):
    question = QuestionFactory(variant=variant)
    answer = AnswerFactory(question=question, answer="")
    for label in labels:
        answer.options.add(AnswerOptionFactory(question=question, answer=label))
    assert answer.answer_string == expected


@pytest.mark.xfail(reason="NGHI LỖI: answer_string trả None, không phải chuỗi", strict=True)
def test_U068_BB_12(make_answer):
    assert make_answer("date", answer=None).answer_string == ""
