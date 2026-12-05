# U110 (QuestionOrgaForm.clean_options) — Bộ test Hộp trắng (C2)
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


def test_question_orga_form_clean_options_none():
    form = question_forms.QuestionOrgaForm.__new__(question_forms.QuestionOrgaForm)
    form.cleaned_data = {"options": None}

    assert form.clean_options() is None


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
