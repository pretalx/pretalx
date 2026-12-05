# U125 (ReviewScoreCategoryForm.save) — Bộ test Hộp trắng (C2)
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


def test_review_score_category_form_save_updates_deletes_and_creates(monkeypatch):
    created = []
    deleted = []
    saved = []

    monkeypatch.setattr(forms.BaseModelForm, "save", lambda self, *a, **kw: "saved-cat")
    monkeypatch.setattr(
        review_forms.ReviewScore.objects,
        "create",
        lambda **kwargs: created.append(kwargs),
    )

    score_unchanged = SimpleNamespace(id=1, value=1, label="One")
    score_delete = SimpleNamespace(
        id=2, value=2, label="Two", delete=lambda: deleted.append(2)
    )
    score_update = SimpleNamespace(
        id=3, value=3, label="Three", save=lambda: saved.append((3, score_update.value, score_update.label))
    )

    form = review_forms.ReviewScoreCategoryForm.__new__(
        review_forms.ReviewScoreCategoryForm
    )
    form._errors = ErrorDict()
    form.label_fields = [
        {"score": score_unchanged},
        {"score": score_delete},
        {"score": score_update},
    ]
    form.new_label_ids = ["new1", "new2", "new3"]
    form.changed_data = ["value_2", "label_3"]
    form.cleaned_data = {
        "value_2": None,
        "label_2": "Two",
        "value_3": 4,
        "label_3": "Four",
        "value_new1": 10,
        "label_new1": "Ten",
        "value_new2": None,
        "label_new2": "MissingValue",
        "value_new3": 11,
        "label_new3": "",
    }

    instance = form.save()

    assert instance == "saved-cat"
    assert deleted == [2]
    assert saved == [(3, 4, "Four")]
    assert created == [{"category": "saved-cat", "value": 10, "label": "Ten"}]
