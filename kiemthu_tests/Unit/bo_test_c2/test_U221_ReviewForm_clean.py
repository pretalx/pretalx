# U221 (ReviewForm.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from django.core.exceptions import ValidationError
from django.forms.utils import ErrorDict
from pretalx.submission.interfaces.forms import review as review_forms


pytestmark = pytest.mark.unit

def _make_score_category_form(monkeypatch, *, cleaned_data, new_label_ids):
    form = review_forms.ReviewScoreCategoryForm.__new__(
        review_forms.ReviewScoreCategoryForm
    )
    forms.BaseForm.__init__(form)
    form._errors = ErrorDict()
    form.read_only = False
    form.fields = {name: forms.CharField(required=False) for name in cleaned_data}
    form.cleaned_data = cleaned_data
    form.new_label_ids = new_label_ids
    monkeypatch.setattr(forms.ModelForm, "clean", lambda self: self.cleaned_data)
    return form


def test_review_form_clean_collects_scores_and_normalizes_dash(monkeypatch):
    captured = {}

    def fake_validate(event, selected_scores):
        captured["event"] = event
        captured["selected"] = selected_scores

    monkeypatch.setattr(forms.ModelForm, "clean", lambda self: self.cleaned_data)
    monkeypatch.setattr(review_forms, "validate_review_scores_present", fake_validate)

    form = review_forms.ReviewForm.__new__(review_forms.ReviewForm)
    forms.BaseForm.__init__(form)
    form._errors = ErrorDict()
    form.read_only = False
    form.fields = {}
    form.event = "event"
    form.categories = [
        SimpleNamespace(id=1),
        SimpleNamespace(id=2),
        SimpleNamespace(id=3),
    ]
    form.cleaned_data = {"score_1": "5", "score_2": "-", "score_3": None}

    result = form.clean()

    assert captured == {"event": "event", "selected": ["5"]}
    assert result["score_2"] == ""
    assert form.errors == {}
