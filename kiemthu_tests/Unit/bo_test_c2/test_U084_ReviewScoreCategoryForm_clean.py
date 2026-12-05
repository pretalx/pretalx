# U084 (ReviewScoreCategoryForm.clean) — Bộ test Hộp trắng (C2)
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


def test_review_score_category_form_clean_ignores_unlabelled_and_none(monkeypatch):
    form = _make_score_category_form(
        monkeypatch,
        cleaned_data={
            "name": "Quality",
            "value_1": 1,
            "label_1": "Low",
            "value_2": None,
            "label_2": "Empty",
            "value_new1": 1,
            "label_new1": "",
        },
        new_label_ids=["new1"],
    )

    result = form.clean()

    assert result["value_1"] == 1
    assert form.errors == {}


def test_review_score_category_form_clean_flags_duplicate_values(monkeypatch):
    form = _make_score_category_form(
        monkeypatch,
        cleaned_data={
            "value_1": 5,
            "label_1": "Good",
            "value_2": 5,
            "label_2": "Great",
            "value_3": 1,
            "label_3": "Low",
        },
        new_label_ids=[],
    )

    form.clean()

    assert "value_1" in form.errors
    assert "value_2" in form.errors
    assert "value_3" not in form.errors
    assert "__all__" in form.errors
