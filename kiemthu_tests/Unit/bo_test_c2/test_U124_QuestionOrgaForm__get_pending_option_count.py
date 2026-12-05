# U124 (QuestionOrgaForm._get_pending_option_count) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from django import forms
from pretalx.common.forms.validators import MaxDateTimeValidator, MinDateTimeValidator
from pretalx.submission.interfaces.forms import question as question_forms
from pretalx.submission.models.question import QuestionTarget


pytestmark = pytest.mark.unit

class _FakeUpload:
    def __init__(self, payload=None, error=None):
        self._payload = payload
        self._error = error

    def read(self):
        if self._error is not None:
            raise self._error
        return self._payload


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
