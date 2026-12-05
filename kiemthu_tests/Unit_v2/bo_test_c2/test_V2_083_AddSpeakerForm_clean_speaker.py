from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms import submission as submission_forms
from pretalx.orga.forms.submission import AddSpeakerForm


def _stub_profile_manager(monkeypatch, result):
    class FakeQS:
        def select_related(self, *args):
            return self

        def first(self):
            return result

    class FakeManager:
        def filter(self, **kwargs):
            return FakeQS()

    monkeypatch.setattr(submission_forms.SpeakerProfile, "objects", FakeManager())


def test_V2_083_C2_branch_empty_value_true():
    # Nhánh L169→L170 (Đúng)
    form = SimpleNamespace(cleaned_data={}, standalone=False, event="EV")
    assert AddSpeakerForm.clean_speaker(form) is None


def test_V2_083_C2_branch_not_profile_email():
    # Nhánh L169→L171 (Sai), L171→L185 (Sai)
    form = SimpleNamespace(
        cleaned_data={"speaker": "bob@example.org"},
        standalone=False,
        event="EV",
    )
    assert AddSpeakerForm.clean_speaker(form) == "bob@example.org"


def test_V2_083_C2_branch_profile_standalone_true():
    # Nhánh L171→L172 (Đúng), L172→L173 (Đúng)
    form = SimpleNamespace(
        cleaned_data={"speaker": "profile:P1"},
        standalone=True,
        event="EV",
    )
    with pytest.raises(forms.ValidationError):
        AddSpeakerForm.clean_speaker(form)


def test_V2_083_C2_branch_profile_not_found(monkeypatch):
    # Nhánh L172→L174 (Sai), L180→L181 (Đúng)
    _stub_profile_manager(monkeypatch, None)
    form = SimpleNamespace(
        cleaned_data={"speaker": "profile:P2"},
        standalone=False,
        event="EV",
    )
    with pytest.raises(forms.ValidationError):
        AddSpeakerForm.clean_speaker(form)


def test_V2_083_C2_branch_profile_found(monkeypatch):
    # Nhánh L172→L174 (Sai), L180→L184 (Sai)
    fake_profile = SimpleNamespace(code="P3")
    _stub_profile_manager(monkeypatch, fake_profile)
    form = SimpleNamespace(
        cleaned_data={"speaker": "profile:P3"},
        standalone=False,
        event="EV",
    )
    assert AddSpeakerForm.clean_speaker(form) is fake_profile
