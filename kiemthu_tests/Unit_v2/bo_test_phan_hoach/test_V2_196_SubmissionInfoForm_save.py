"""V2-196 (SubmissionInfoForm.save) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.default_values`, `commit`, `self.cleaned_data` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-196 (SubmissionInfoForm.save) — Bộ test Phân hoạch
from unittest.mock import MagicMock
from django import forms

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm


def _make_form(default_values, cleaned_data):
    form = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form.default_values = default_values
    form.cleaned_data = cleaned_data
    form.instance = MagicMock()
    return form


def test_V2_196_BB_01(monkeypatch):
    saved = object()
    calls = []
    monkeypatch.setattr(
        forms.ModelForm,
        "save",
        lambda self, commit=True, **kw: calls.append((commit, kw)) or saved,
    )
    form = _make_form({"title": "Talk"}, {"image": "img.png"})

    res = form.save(commit=True)

    assert res is saved
    assert form.instance.title == "Talk"
    assert calls == [(True, {})]
    form.instance.process_image.assert_called_once_with("image")


def test_V2_196_BB_02(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form({}, {"title": "X"})

    res = form.save(commit=True)

    assert res is saved
    form.instance.process_image.assert_not_called()


def test_V2_196_BB_03(monkeypatch):
    saved = object()
    calls = []
    monkeypatch.setattr(
        forms.ModelForm,
        "save",
        lambda self, commit=True, **kw: calls.append((commit, kw)) or saved,
    )
    form = _make_form({"duration": 30}, {"image": "img.png"})

    res = form.save(commit=False)

    assert res is saved
    assert form.instance.duration == 30
    assert calls == [(False, {})]
    form.instance.process_image.assert_not_called()


def test_V2_196_BB_04(monkeypatch):
    saved = object()
    calls = []
    monkeypatch.setattr(
        forms.ModelForm,
        "save",
        lambda self, commit=True, **kw: calls.append((commit, kw)) or saved,
    )
    form = _make_form({}, {})

    res = form.save(commit=False, extra="k")

    assert res is saved
    assert calls == [(False, {"extra": "k"})]
    form.instance.process_image.assert_not_called()
