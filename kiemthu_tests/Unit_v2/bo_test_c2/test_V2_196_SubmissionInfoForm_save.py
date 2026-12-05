# V2-196 (SubmissionInfoForm.save) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django import forms

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm

pytestmark = pytest.mark.unit


def test_submission_info_form_save_loop_and_image_true(monkeypatch):
    """Phủ nhánh L199->L200 (lặp 2 lần), L199->L201 (thoát), L204->L205 (Đúng)."""
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form.default_values = {"k1": "v1", "k2": "v2"}
    form.cleaned_data = {"image": "pic.png"}
    form.instance = SimpleNamespace(process_image=MagicMock())

    res = form.save(commit=True)

    assert res is saved
    assert form.instance.k1 == "v1"
    assert form.instance.k2 == "v2"
    form.instance.process_image.assert_called_once_with("image")


def test_submission_info_form_save_empty_loop_and_image_false(monkeypatch):
    """Phủ nhánh L199->L201 (0 lần lặp) và L204->L206 (Sai: commit=False hoặc không có 'image')."""
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)

    form1 = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form1.default_values = {}
    form1.cleaned_data = {"image": "pic.png"}
    form1.instance = SimpleNamespace(process_image=MagicMock())
    assert form1.save(commit=False) is saved
    form1.instance.process_image.assert_not_called()

    form2 = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form2.default_values = {"k1": "v1"}
    form2.cleaned_data = {}
    form2.instance = SimpleNamespace(process_image=MagicMock())
    assert form2.save(commit=True) is saved
    assert form2.instance.k1 == "v1"
    form2.instance.process_image.assert_not_called()
