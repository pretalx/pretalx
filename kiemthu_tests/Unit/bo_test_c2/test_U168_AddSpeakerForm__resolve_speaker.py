# U168 (AddSpeakerForm._resolve_speaker) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import submission as submission_forms
from pretalx.person.models import SpeakerProfile


pytestmark = pytest.mark.unit

def _make_event(*, named_locales=None, locale="en"):
    return SimpleNamespace(
        orga_urls=SimpleNamespace(speaker_search="/orga/speakers/search"),
        named_locales=named_locales if named_locales is not None else [("en", "English")],
        locale=locale,
    )


def test_add_speaker_form_resolve_speaker_returns_selected_profile():
    form = object.__new__(submission_forms.AddSpeakerForm)
    profile = SpeakerProfile()
    form.cleaned_data = {"speaker": profile}

    assert form._resolve_speaker(user=None) is profile


def test_add_speaker_form_resolve_speaker_returns_existing_by_email(monkeypatch):
    form = object.__new__(submission_forms.AddSpeakerForm)
    form.event = SimpleNamespace(slug="conf")
    form.cleaned_data = {"speaker": None, "email": "ada@example.com"}
    existing = SimpleNamespace(email="ada@example.com")
    monkeypatch.setattr(
        submission_forms,
        "speaker_by_email",
        lambda event, email: existing if email == "ada@example.com" else None,
    )

    assert form._resolve_speaker(user=None) is existing


def test_add_speaker_form_resolve_speaker_creates_new_profile(monkeypatch):
    form = object.__new__(submission_forms.AddSpeakerForm)
    form.event = SimpleNamespace(slug="conf")
    form.created_profile = False
    form.cleaned_data = {
        "speaker": None,
        "email": "new@example.com",
        "name": "New Speaker",
        "locale": "",
    }
    user = SimpleNamespace(pk=5)
    created = SimpleNamespace(pk=10)
    monkeypatch.setattr(submission_forms, "speaker_by_email", lambda ev, em: None)
    captured = {}

    def fake_create(event, **kwargs):
        captured["event"] = event
        captured["kwargs"] = kwargs
        return created

    monkeypatch.setattr(submission_forms, "create_speaker_profile", fake_create)

    result = form._resolve_speaker(user=user)

    assert result is created
    assert form.created_profile is True
    assert captured["event"] is form.event
    assert captured["kwargs"] == {
        "name": "New Speaker",
        "email": "new@example.com",
        "locale": None,
        "log_user": user,
    }
