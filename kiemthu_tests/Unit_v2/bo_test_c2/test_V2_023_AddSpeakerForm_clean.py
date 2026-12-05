# V2-023 (AddSpeakerForm.clean) — Bộ test Hộp trắng (C2)
import pytest
from django import forms

from pretalx.orga.forms import submission as sub_forms
from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit


class _FakeSpeakerProfile:
    def __init__(self, is_managed=False, effective_email=""):
        self.is_managed = is_managed
        self.effective_email = effective_email


class _StubForm(AddSpeakerForm):
    def __init__(self, cleaned_data):
        self.cleaned_data = dict(cleaned_data)
        self.added_errors = []
        self.validated_invite_calls = []

    def add_error(self, field, error):
        self.added_errors.append((field, str(error)))

    def _validate_invite_text(self, data):
        self.validated_invite_calls.append(data)


@pytest.fixture(autouse=True)
def _patch_deps(monkeypatch):
    monkeypatch.setattr(sub_forms, "SpeakerProfile", _FakeSpeakerProfile)
    monkeypatch.setattr(forms.Form, "clean", lambda self: self.cleaned_data)


def test_c2_L190_true_L191_true_L192_true():
    """Phủ nhánh: L190->L191 (Đúng), L191->L192 (Đúng), L192->L193 (Đúng)."""
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="")
    f = _StubForm({"speaker": spk, "send_invite": True})
    f.clean()
    assert f.added_errors[0][0] == "send_invite"


def test_c2_L190_true_L191_true_L192_false():
    """Phủ nhánh: L190->L191 (Đúng), L191->L192 (Đúng), L192->L200 (Sai)."""
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="ok@example.com")
    f = _StubForm({"speaker": spk, "send_invite": True})
    f.clean()
    assert len(f.validated_invite_calls) == 1
    assert not f.added_errors


def test_c2_L190_true_L191_false():
    """Phủ nhánh: L190->L191 (Đúng), L191->L201 (Sai)."""
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="")
    f = _StubForm({"speaker": spk, "send_invite": False})
    f.clean()
    assert not f.added_errors
    assert not f.validated_invite_calls


def test_c2_L190_false_L203_true_L205_true_L206_true():
    """Phủ nhánh: L190->L203 (Sai), L203->L204 (Đúng), L205->L206 (Đúng), L206->L207 (Đúng)."""
    f = _StubForm({"speaker": "user@example.com", "send_invite": True})
    res = f.clean()
    assert res["email"] == "user@example.com"
    assert len(f.validated_invite_calls) == 1


def test_c2_L190_false_L203_false_L205_true_L206_false():
    """Phủ nhánh: L190->L203 (Sai), L203->L205 (Sai), L205->L206 (Đúng), L206->L215 (Sai)."""
    f = _StubForm({"speaker": "", "email": "user@example.com", "send_invite": False})
    f.clean()
    assert not f.validated_invite_calls
    assert not f.added_errors


def test_c2_L205_false_L208_true():
    """Phủ nhánh: L203->L205 (Sai), L205->L208 (Sai), L208->L209 (Đúng)."""
    f = _StubForm({"speaker": None, "email": "", "name": "Bob", "confirm_email_less": False})
    f.clean()
    assert f.added_errors[0][0] == "confirm_email_less"


def test_c2_L205_false_L208_false():
    """Phủ nhánh: L205->L208 (Sai), L208->L215 (Sai)."""
    f = _StubForm({"speaker": None, "email": "", "name": "", "confirm_email_less": False})
    f.clean()
    assert not f.added_errors
