"""V2-364 (SpeakerLoginInfoForm.save) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.changed_data`, `self.cleaned_data.get("contact_email")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-364 (SpeakerLoginInfoForm.save) — Bộ test Phân hoạch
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


def _make_form(changed_data, cleaned_data, old_email="old@ex.com"):
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = list(changed_data)
    form.cleaned_data = dict(cleaned_data)
    form.speaker = SimpleNamespace(email=old_email, save=MagicMock())
    return form


def test_V2_364_BB_01(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["contact_email"], {"contact_email": "new@ex.com"})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "new@ex.com"
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )


def test_V2_364_BB_02(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["contact_email"], {"contact_email": ""})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email is None
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )


def test_V2_364_BB_03(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["email"], {"email": "u@ex.com"})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "old@ex.com"
    form.speaker.save.assert_not_called()
    apply_mock.assert_not_called()
