# Biến đầu vào được kiểm thử: `data["subject"]` (từ `super().clean()`), `data["text"]` (từ `super().clean()`)
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-186 · SpeakerInviteForm.clean — Bộ test Giá trị biên & Cận biên."""

from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerInviteForm


def _make_form(monkeypatch, cleaned_data):
    form = SpeakerInviteForm.__new__(SpeakerInviteForm)
    form.template = object()
    form.add_error = MagicMock()
    monkeypatch.setattr(forms.Form, "clean", lambda self: cleaned_data)
    placeholders = {"url": "URL"}
    monkeypatch.setattr(profile_mod, "placeholders_for_template", lambda tpl: placeholders)
    validator = MagicMock()
    monkeypatch.setattr(profile_mod, "validate_invitation_text", validator)
    return form, placeholders, validator


def test_V2_186_BB_06_min_length_zero_both_fields(monkeypatch):
    data = {"subject": "", "text": ""}
    form, _, validator = _make_form(monkeypatch, data)

    assert form.clean() == data
    validator.assert_not_called()


def test_V2_186_BB_07_subject_length_one_text_length_zero(monkeypatch):
    data = {"subject": "a", "text": ""}
    form, placeholders, validator = _make_form(monkeypatch, data)

    assert form.clean() == data
    validator.assert_called_once_with("a", placeholders, require_invitation_link=False)


def test_V2_186_BB_08_subject_length_zero_text_length_one(monkeypatch):
    data = {"subject": "", "text": "b"}
    form, placeholders, validator = _make_form(monkeypatch, data)

    assert form.clean() == data
    validator.assert_called_once_with("b", placeholders, require_invitation_link=True)
