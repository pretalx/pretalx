"""V2-196 (SubmissionInfoForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.default_values
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): commit, self.cleaned_data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock
from django import forms
from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm
from types import SimpleNamespace

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_form_bva(default_values):
    form = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form.default_values = default_values
    form.cleaned_data = {}
    form.instance = SimpleNamespace(process_image=MagicMock())
    return form

def test_V2_196_BB_05(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form_bva({})

    res = form.save()

    assert res is saved
    assert set(vars(form.instance).keys()) == {"process_image"}

def test_V2_196_BB_06(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form_bva({"a": 1})

    res = form.save()

    assert res is saved
    assert form.instance.a == 1

def test_V2_196_BB_07(monkeypatch):
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = _make_form_bva({"a": 1, "b": 2})

    res = form.save()

    assert res is saved
    assert form.instance.a == 1
    assert form.instance.b == 2
