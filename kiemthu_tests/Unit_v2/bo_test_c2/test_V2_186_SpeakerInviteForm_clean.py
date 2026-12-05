"""V2-186 · SpeakerInviteForm.clean — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerInviteForm


def _setup(monkeypatch, cleaned_data, validate_side_effect=None):
    form = SpeakerInviteForm.__new__(SpeakerInviteForm)
    form.template = "tpl"
    form.add_error = MagicMock()
    monkeypatch.setattr(forms.Form, "clean", lambda self: cleaned_data)
    monkeypatch.setattr(profile_mod, "placeholders_for_template", lambda tpl: ["p"])
    validator = MagicMock(side_effect=validate_side_effect)
    monkeypatch.setattr(profile_mod, "validate_invitation_text", validator)
    return form, validator


def test_V2_186_C2_01_falsy_values_skip_validation(monkeypatch):
    # Phủ L236->L237 (lặp), L237->L236 (Sai), L236->L244 (thoát vòng lặp)
    form, validator = _setup(monkeypatch, {})
    assert form.clean() == {}
    validator.assert_not_called()
    form.add_error.assert_not_called()


def test_V2_186_C2_02_truthy_values_pass_and_raise_validation_error(monkeypatch):
    # Phủ L237->L238 (Đúng), nhánh try thành công (subject) và nhánh except (text)
    err = forms.ValidationError("bad text")
    form, validator = _setup(
        monkeypatch,
        {"subject": "Subj", "text": "Body"},
        validate_side_effect=[None, err],
    )
    result = form.clean()
    assert result == {"subject": "Subj", "text": "Body"}
    assert validator.call_count == 2
    form.add_error.assert_called_once_with("text", err)
