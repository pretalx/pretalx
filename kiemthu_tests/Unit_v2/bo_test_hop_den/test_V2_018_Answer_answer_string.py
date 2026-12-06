"""V2-018 (Answer.answer_string) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): options
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): question.variant, answer (text), boolean_answer, datetime answer có tz, answer_file
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import zoneinfo
from types import SimpleNamespace

import pytest
from django.conf import settings
from django.utils import translation
from django.utils.formats import date_format

from pretalx.submission.models.question import Answer


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

BERLIN = zoneinfo.ZoneInfo("Europe/Berlin")


class _StubAnswer:
    event = property(Answer.event.func)
    boolean_answer = property(Answer.boolean_answer.func)
    answer_string = Answer.answer_string

    def __init__(self, variant, *, answer=None, answer_file=None, options=()):
        self.question = SimpleNamespace(
            variant=variant, event=SimpleNamespace(tz=BERLIN)
        )
        self.answer = answer
        self.answer_file = (
            SimpleNamespace(url=f"{settings.MEDIA_URL}{answer_file}")
            if answer_file
            else None
        )
        option_objs = [SimpleNamespace(answer=label) for label in options]
        self.options = SimpleNamespace(all=lambda: option_objs)


@pytest.fixture
def make_answer():
    def _make(variant, **kwargs):
        return _StubAnswer(variant, **kwargs)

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
    ids=[
        "V2-018-BB-01",
        "V2-018-BB-02",
        "V2-018-BB-03",
        "V2-018-BB-04",
        "V2-018-BB-05",
        "V2-018-BB-10",
        "V2-018-BB-13",
    ],
)
def test_answer_string_simple(make_answer, variant, kwargs, expected):
    with translation.override("en"):
        assert str(make_answer(variant, **kwargs).answer_string) == expected


def test_V2_018_BB_06(make_answer):
    with translation.override("en"):
        result = make_answer("date", answer="2026-03-05").answer_string
        assert result == date_format(dt.date(2026, 3, 5), "SHORT_DATE_FORMAT")


@pytest.mark.parametrize(
    "answer",
    ["2026-03-05T10:00:00+00:00", "2026-03-05T10:00:00"],
    ids=["V2-018-BB-07", "V2-018-BB-08"],
)
def test_answer_string_datetime(make_answer, answer):
    hour = 11 if "+" in answer else 10
    expected_dt = dt.datetime(2026, 3, 5, hour, 0, tzinfo=BERLIN)
    with translation.override("en"):
        result = make_answer("datetime", answer=answer).answer_string
        assert result == date_format(expected_dt, "SHORT_DATETIME_FORMAT")


def test_V2_018_BB_09(make_answer):
    answer = make_answer("file", answer_file="q/x.pdf")
    assert answer.answer_string == f"{settings.MEDIA_URL}q/x.pdf"


@pytest.mark.parametrize(
    "variant, labels, expected", [("choices", ["Red"], "Red")], ids=["V2-018-BB-11"]
)
def test_answer_string_options(make_answer, variant, labels, expected):
    answer = make_answer(variant, answer="", options=labels)
    assert answer.answer_string == expected


# NGHI LỖI: answer_string trả None, không phải chuỗi
def test_V2_018_BB_12(make_answer):
    assert make_answer("date", answer=None).answer_string == ""


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "variant, labels, expected",
    [("choices", [], ""), ("multiple_choice", ["Red", "Blue"], "Red, Blue")],
    ids=["V2-018-BB-14", "V2-018-BB-15"],
)
def test_answer_string_options_bva(make_answer, variant, labels, expected):
    answer = make_answer(variant, answer="", options=labels)
    assert answer.answer_string == expected
