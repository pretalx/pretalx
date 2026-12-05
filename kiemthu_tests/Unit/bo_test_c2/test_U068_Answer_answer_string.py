# U068 (Answer.answer_string) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from pretalx.submission.models.question import Answer


pytestmark = pytest.mark.unit

def _make_answer(
    variant,
    *,
    answer=None,
    boolean_answer=None,
    answer_file=None,
    options=(),
):
    return SimpleNamespace(
        question=SimpleNamespace(variant=variant),
        answer=answer,
        boolean_answer=boolean_answer,
        answer_file=answer_file,
        options=SimpleNamespace(all=lambda: options),
        event=SimpleNamespace(tz=ZoneInfo("UTC")),
    )


@pytest.mark.parametrize(
    ("variant", "answer", "expected"),
    (
        ("number", "42", "42"),
        ("string", "", ""),
        ("text", None, ""),
        ("url", "https://pretalx.com", "https://pretalx.com"),
    ),
)
def test_answer_string_text_variants(variant, answer, expected):
    obj = _make_answer(variant, answer=answer)

    assert Answer.answer_string.fget(obj) == expected


@pytest.mark.parametrize(
    ("boolean_answer", "expected"),
    (
        (True, "Yes"),
        (False, "No"),
        (None, ""),
    ),
)
def test_answer_string_boolean_variant(boolean_answer, expected):
    obj = _make_answer("boolean", boolean_answer=boolean_answer)

    assert str(Answer.answer_string.fget(obj)) == expected


def test_answer_string_date_and_datetime_variants():
    date_obj = _make_answer("date", answer="2026-05-10")
    naive_dt_obj = _make_answer("datetime", answer="2026-05-10T12:30:00")
    aware_dt_obj = _make_answer("datetime", answer="2026-05-10T12:30:00+00:00")
    invalid_obj = _make_answer("date", answer="not-a-date")

    assert Answer.answer_string.fget(date_obj)
    assert Answer.answer_string.fget(naive_dt_obj)
    assert Answer.answer_string.fget(aware_dt_obj)
    assert Answer.answer_string.fget(invalid_obj) == "not-a-date"


def test_answer_string_file_and_choice_variants():
    with_file = _make_answer(
        "file", answer_file=SimpleNamespace(url="/media/upload.pdf")
    )
    without_file = _make_answer("file", answer_file=None)
    choices = _make_answer(
        "choices",
        options=[SimpleNamespace(answer="Alpha"), SimpleNamespace(answer="Beta")],
    )

    assert Answer.answer_string.fget(with_file) == "/media/upload.pdf"
    assert Answer.answer_string.fget(without_file) == ""
    assert Answer.answer_string.fget(choices) == "Alpha, Beta"
