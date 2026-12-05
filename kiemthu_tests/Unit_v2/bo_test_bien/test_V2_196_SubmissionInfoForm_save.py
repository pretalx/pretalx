"""V2-196 (SubmissionInfoForm.save) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.default_values` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-196 (SubmissionInfoForm.save) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock
from django import forms

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm


def _make_form(default_values):
    form = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form.default_values = default_values
    form.cleaned_data = {}
    form.instance = SimpleNamespace(process_image=MagicMock())
    return form


def test_V2_196_BB_05(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form({})

    res = form.save()

    assert res is saved
    assert set(vars(form.instance).keys()) == {"process_image"}


def test_V2_196_BB_06(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form({"a": 1})

    res = form.save()

    assert res is saved
    assert form.instance.a == 1


def test_V2_196_BB_07(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form({"a": 1, "b": 2})

    res = form.save()

    assert res is saved
    assert form.instance.a == 1
    assert form.instance.b == 2
