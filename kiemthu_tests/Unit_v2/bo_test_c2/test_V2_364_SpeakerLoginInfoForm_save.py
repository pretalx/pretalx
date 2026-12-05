# V2-364 (SpeakerLoginInfoForm.save) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.db import transaction
from pretalx.person.interfaces.forms import auth as auth_forms
from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm


pytestmark = pytest.mark.unit


def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)
    parent_calls = []
    apply_mock = MagicMock()
    monkeypatch.setattr(LoginInfoForm, "save", lambda self: parent_calls.append(self))
    monkeypatch.setattr(auth_forms, "apply_speaker_profile_changes", apply_mock)
    return parent_calls, apply_mock


def test_V2_364_c2_contact_email_changed(monkeypatch):
    """Phủ nhánh L205->L206 (Đúng): 'contact_email' in self.changed_data."""
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = ["contact_email"]
    form.cleaned_data = {"contact_email": "c@ex.com"}
    form.speaker = SimpleNamespace(email="old@ex.com", save=MagicMock())

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "c@ex.com"
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )


def test_V2_364_c2_contact_email_not_changed(monkeypatch):
    """Phủ nhánh L205->thoát hàm (Sai): 'contact_email' not in self.changed_data."""
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = []
    form.cleaned_data = {}
    form.speaker = SimpleNamespace(email="old@ex.com", save=MagicMock())

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "old@ex.com"
    form.speaker.save.assert_not_called()
    apply_mock.assert_not_called()
