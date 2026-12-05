# V2-363 (SpeakerLoginInfoForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm


pytestmark = pytest.mark.unit


def _make_parent_stub(email_disabled):
    def fake_init(self, *args, user=None, **kwargs):
        self.user = user
        self.fields = {
            "email": SimpleNamespace(disabled=email_disabled, help_text="parent_help"),
            "old_password": SimpleNamespace(required=True, help_text=""),
            "contact_email": SimpleNamespace(
                widget=SimpleNamespace(attrs={}),
                help_text="",
            ),
        }

    return fake_init


def test_V2_363_c2_email_not_disabled(monkeypatch):
    """Phủ nhánh L156->L157 (Đúng): not self.fields['email'].disabled."""
    monkeypatch.setattr(LoginInfoForm, "__init__", _make_parent_stub(email_disabled=False))
    speaker = SimpleNamespace(
        email="s@ex.com",
        user=SimpleNamespace(email="u@ex.com"),
        event=SimpleNamespace(slug="ev"),
    )

    form = SpeakerLoginInfoForm(speaker=speaker)

    assert "Used to log in" in str(form.fields["email"].help_text)
    assert form.fields["old_password"].required is False
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "u@ex.com"


def test_V2_363_c2_email_disabled(monkeypatch):
    """Phủ nhánh L156->L161 (Sai): self.fields['email'].disabled == True."""
    monkeypatch.setattr(LoginInfoForm, "__init__", _make_parent_stub(email_disabled=True))
    speaker = SimpleNamespace(
        email="s@ex.com",
        user=SimpleNamespace(email="u@ex.com"),
        event=SimpleNamespace(slug="ev"),
    )

    form = SpeakerLoginInfoForm(speaker=speaker)

    assert form.fields["email"].help_text == "parent_help"
    assert form.fields["old_password"].required is False
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "u@ex.com"
