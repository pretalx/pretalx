# U195 (QuestionsForm.save) — Bộ test Hộp trắng (C2)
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
