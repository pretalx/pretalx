import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pytest
from django import forms

from pretalx.common.forms.validators import MaxDateTimeValidator, MinDateTimeValidator
from pretalx.submission.interfaces.forms import question as question_forms
from pretalx.submission.models.question import QuestionTarget

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("required", "initial", "default_answer", "expected_initial", "expected_req_attr"),
    (
        (True, "True", "", True, "required"),
        (False, "False", "True", False, None),
        (False, None, "yes", True, None),
        (False, "", "", False, None),
    ),
)
def test_build_boolean_sets_required_attr_and_initial(
    required, initial, default_answer, expected_initial, expected_req_attr
):
    question = SimpleNamespace(required=required, default_answer=default_answer)

    field = question_forms._build_boolean(
        question=question, initial=initial, help_text="Help"
    )

    assert isinstance(field, forms.BooleanField)
    assert field.initial is expected_initial
    assert field.widget.attrs.get("required") == expected_req_attr


@pytest.mark.parametrize(
    ("min_dt", "max_dt", "initial", "expected_validators"),
    (
        (
            dt.datetime(2026, 1, 1, 9, 0, tzinfo=dt.timezone.utc),
            dt.datetime(2026, 1, 2, 18, 0, tzinfo=dt.timezone.utc),
            "2026-01-01T12:00:00+00:00",
            (MinDateTimeValidator, MaxDateTimeValidator),
        ),
        (None, None, None, ()),
    ),
)
def test_build_datetime_sets_bounds_validators_and_initial(
    min_dt, max_dt, initial, expected_validators
):
    tz = ZoneInfo("Europe/Berlin")
    question = SimpleNamespace(
        min_datetime=min_dt,
        max_datetime=max_dt,
        event=SimpleNamespace(tz=tz),
    )

    field = question_forms._build_datetime(
        question=question, initial=initial, help_text="Pick a time"
    )

    if min_dt:
        assert field.widget.attrs["min"] == min_dt.isoformat()
    else:
        assert "min" not in field.widget.attrs
    if max_dt:
        assert field.widget.attrs["max"] == max_dt.isoformat()
    else:
        assert "max" not in field.widget.attrs
    if initial:
        assert field.initial == dt.datetime(2026, 1, 1, 13, 0, tzinfo=tz)
    else:
        assert field.initial is None
    assert tuple(type(v) for v in field.validators) == expected_validators


def test_questions_form_save_uses_default_and_override_targets(monkeypatch):
    saved_calls = []

    def fake_save_answer(*, question, value, existing, target_object):
        saved_calls.append((question.pk, value, existing, target_object))
        return f"saved-{question.pk}"

    monkeypatch.setattr(question_forms, "save_answer", fake_save_answer)

    form = question_forms.QuestionsForm.__new__(question_forms.QuestionsForm)
    form.submission = "default-sub"
    form.speaker = "default-spk"
    form.review = "default-rev"
    form.fields = {
        "q1": SimpleNamespace(
            question=SimpleNamespace(pk=1, target=QuestionTarget.SUBMISSION),
            answer="old-1",
        ),
        "q2": SimpleNamespace(
            question=SimpleNamespace(pk=2, target=QuestionTarget.SPEAKER),
            answer=None,
        ),
        "q3": SimpleNamespace(
            question=SimpleNamespace(pk=3, target=QuestionTarget.REVIEWER),
            answer=None,
        ),
    }
    form.cleaned_data = {"q1": "v1", "q2": "v2", "q3": "v3"}

    form.save(submission="override-sub")

    assert saved_calls == [
        (1, "v1", "old-1", "override-sub"),
        (2, "v2", None, "default-spk"),
        (3, "v3", None, "default-rev"),
    ]
    assert form.fields["q1"].answer == "saved-1"
    assert form.fields["q2"].answer == "saved-2"


def test_questions_form_save_raises_when_target_missing():
    form = question_forms.QuestionsForm.__new__(question_forms.QuestionsForm)
    form.submission = None
    form.speaker = None
    form.review = None
    form.fields = {
        "q1": SimpleNamespace(
            question=SimpleNamespace(pk=99, target=QuestionTarget.SUBMISSION),
            answer=None,
        )
    }
    form.cleaned_data = {"q1": "val"}

    with pytest.raises(ValueError, match="Cannot save answer to question 99"):
        form.save()


def test_questions_form_save_empty_cleaned_data():
    form = question_forms.QuestionsForm.__new__(question_forms.QuestionsForm)
    form.submission = None
    form.speaker = None
    form.review = None
    form.fields = {}
    form.cleaned_data = {}

    form.save()


class _FakeUpload:
    def __init__(self, payload=None, error=None):
        self._payload = payload
        self._error = error

    def read(self):
        if self._error is not None:
            raise self._error
        return self._payload


def test_question_orga_form_clean_options_none():
    form = question_forms.QuestionOrgaForm.__new__(question_forms.QuestionOrgaForm)
    form.cleaned_data = {"options": None}

    assert form.clean_options() is None


def test_question_orga_form_clean_options_read_error():
    form = question_forms.QuestionOrgaForm.__new__(question_forms.QuestionOrgaForm)
    form.cleaned_data = {"options": _FakeUpload(error=OSError("disk error"))}

    with pytest.raises(forms.ValidationError):
        form.clean_options()


def test_question_orga_form_clean_options_valid_json_list_of_dicts():
    form = question_forms.QuestionOrgaForm.__new__(question_forms.QuestionOrgaForm)
    form.cleaned_data = {"options": _FakeUpload(b'[{"en": "Yes"}, {"en": "No"}]')}

    result = form.clean_options()

    assert [str(item) for item in result] == ["Yes", "No"]


@pytest.mark.parametrize(
    ("payload", "expected"),
    (
        (b'{"not": "a list"}', ['{"not": "a list"}']),
        (b'["plain", "strings"]', ['["plain", "strings"]']),
        (b"First\n\n  Second  \n", ["First", "Second"]),
    ),
)
def test_question_orga_form_clean_options_falls_back_to_lines(payload, expected):
    form = question_forms.QuestionOrgaForm.__new__(question_forms.QuestionOrgaForm)
    form.cleaned_data = {"options": _FakeUpload(payload)}

    assert form.clean_options() == expected


@pytest.mark.parametrize(
    ("pk", "existing_count", "cleaned_data", "formset", "expected"),
    (
        (1, 3, {"options": ["a", "b"], "options_replace": True}, None, 2),
        (1, 3, {"options": ["a", "b"], "options_replace": False}, None, 5),
        (None, 0, {"options": ["a", "b"], "options_replace": False}, None, 2),
        (1, 4, {}, None, 4),
        (1, 4, {}, SimpleNamespace(is_valid=lambda: False), 4),
        (
            1,
            4,
            {},
            SimpleNamespace(
                is_valid=lambda: True,
                cleaned_data=[
                    {"answer": "A", "DELETE": False},
                    {"answer": "B", "DELETE": True},
                    {"answer": "", "DELETE": False},
                ],
            ),
            1,
        ),
    ),
)
def test_question_orga_form_get_pending_option_count(
    pk, existing_count, cleaned_data, formset, expected
):
    form = question_forms.QuestionOrgaForm.__new__(question_forms.QuestionOrgaForm)
    form.instance = SimpleNamespace(
        pk=pk, options=SimpleNamespace(count=lambda: existing_count)
    )
    form.cleaned_data = cleaned_data
    form.option_formset = formset

    assert form._get_pending_option_count() == expected
