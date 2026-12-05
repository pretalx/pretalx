# U307 (_build_boolean) — Bộ test Hộp trắng (C2)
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
