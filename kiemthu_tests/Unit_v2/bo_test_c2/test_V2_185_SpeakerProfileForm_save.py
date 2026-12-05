from types import SimpleNamespace
from unittest.mock import MagicMock

from django import forms
from django.db import transaction

from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.interfaces.forms.profile import SpeakerProfileForm


def _setup_form(monkeypatch, *, fields, cleaned_data):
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
    form.changed_data = ["name"]
    form.initial = {"email": "old@example.com"}
    return form, super_save, apply_stub


def test_V2_185_C2_01_both_fields_present_true_true(monkeypatch):
    """Phủ nhánh L162→L163 (True) và L166→L167 (True)."""
    avatar_field = SimpleNamespace(save=MagicMock())
    avail_field = SimpleNamespace(save=MagicMock())
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={"avatar": avatar_field, "availabilities": avail_field},
        cleaned_data={"name": "Alice", "avatar": "av.png", "availabilities": ["t1"]},
    )

    result = form.save(commit=False)

    assert result is form.instance
    assert form.instance.name == "Alice"
    super_save.assert_called_once_with(commit=False)
    avatar_field.save.assert_called_once_with(form.instance, form.user, "av.png")
    avail_field.save.assert_called_once_with(form.instance, ["t1"])
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email="old@example.com")


def test_V2_185_C2_02_neither_field_present_false_false(monkeypatch):
    """Phủ nhánh L162→L166 (False) và L166→L170 (False)."""
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={},
        cleaned_data={"name": "Bob"},
    )

    result = form.save()

    assert result is form.instance
    assert form.instance.name == "Bob"
    super_save.assert_called_once_with()
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email="old@example.com")
