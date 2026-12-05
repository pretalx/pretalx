"""V2-185 (SpeakerProfileForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django import forms

from django.db import transaction

from pretalx.person.interfaces.forms import profile as profile_forms

from pretalx.person.interfaces.forms.profile import SpeakerProfileForm

def _setup_form(monkeypatch, *, fields, cleaned_data, changed_data=None, initial=None):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *exc: False)

    super_save = MagicMock()
    monkeypatch.setattr(forms.ModelForm, "save", super_save)

    apply_stub = MagicMock()
    monkeypatch.setattr(profile_forms, "apply_speaker_profile_changes", apply_stub)

    form = SpeakerProfileForm.__new__(SpeakerProfileForm)
    form.instance = SimpleNamespace(name=None)
    form.user = SimpleNamespace(pk=1)
    form.fields = fields
    form.cleaned_data = cleaned_data
    form.changed_data = changed_data if changed_data is not None else ["name"]
    form.initial = initial if initial is not None else {}
    return form, super_save, apply_stub

def test_V2_185_BB_01_without_avatar_and_availabilities(monkeypatch):
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={},
        cleaned_data={"name": "Alice"},
        changed_data=["name", "email"],
        initial={"email": "old@x.com"},
    )

    result = form.save(commit=True)

    assert result is form.instance
    assert form.instance.name == "Alice"
    super_save.assert_called_once_with(commit=True)
    apply_stub.assert_called_once_with(form.instance, ["name", "email"], old_email="old@x.com")

def test_V2_185_BB_02_with_avatar_only(monkeypatch):
    avatar_field = SimpleNamespace(save=MagicMock())
    form, _, apply_stub = _setup_form(
        monkeypatch,
        fields={"avatar": avatar_field},
        cleaned_data={"name": "Bob", "avatar": "img.png"},
    )

    result = form.save()

    assert result is form.instance
    avatar_field.save.assert_called_once_with(form.instance, form.user, "img.png")
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email=None)

def test_V2_185_BB_03_with_availabilities_only(monkeypatch):
    avail_field = SimpleNamespace(save=MagicMock())
    form, _, apply_stub = _setup_form(
        monkeypatch,
        fields={"availabilities": avail_field},
        cleaned_data={"name": "Carol", "availabilities": ["slot1"]},
    )

    result = form.save()

    assert result is form.instance
    avail_field.save.assert_called_once_with(form.instance, ["slot1"])
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email=None)

def test_V2_185_BB_04_with_both_avatar_and_availabilities(monkeypatch):
    avatar_field = SimpleNamespace(save=MagicMock())
    avail_field = SimpleNamespace(save=MagicMock())
    form, _, _ = _setup_form(
        monkeypatch,
        fields={"avatar": avatar_field, "availabilities": avail_field},
        cleaned_data={"name": "Dan", "avatar": "a.jpg", "availabilities": ["s1"]},
    )

    result = form.save()

    assert result is form.instance
    avatar_field.save.assert_called_once_with(form.instance, form.user, "a.jpg")
    avail_field.save.assert_called_once_with(form.instance, ["s1"])

def test_V2_185_BB_05_missing_name_raises_key_error(monkeypatch):
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={},
        cleaned_data={},
    )

    with pytest.raises(KeyError):
        form.save()

    super_save.assert_not_called()
    apply_stub.assert_not_called()
