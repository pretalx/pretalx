"""V2-186 (SpeakerInviteForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data["subject"] (từ super().clean()), data["text"] (từ super().clean()), `data["subject"]` (từ `super().clean()`), `data["text"]` (từ `super().clean()`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock
from django import forms
from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerInviteForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_form(monkeypatch, cleaned_data, validate_side_effect=None):
    form = SpeakerInviteForm.__new__(SpeakerInviteForm)
    form.template = object()
    form.add_error = MagicMock()
    monkeypatch.setattr(forms.Form, "clean", lambda self: cleaned_data)
    placeholders = {"name": "Name", "url": "URL"}
    monkeypatch.setattr(profile_mod, "placeholders_for_template", lambda tpl: placeholders)
    validator = MagicMock(side_effect=validate_side_effect)
    monkeypatch.setattr(profile_mod, "validate_invitation_text", validator)
    return form, placeholders, validator

def test_V2_186_BB_01_both_subject_and_text_valid(monkeypatch):
    data = {"subject": "Hello {name}", "text": "Join {url}"}
    form, placeholders, validator = _make_form(monkeypatch, data)

    result = form.clean()

    assert result == data
    assert validator.call_count == 2
    validator.assert_any_call("Hello {name}", placeholders, require_invitation_link=False)
    validator.assert_any_call("Join {url}", placeholders, require_invitation_link=True)
    form.add_error.assert_not_called()

def test_V2_186_BB_02_both_subject_and_text_empty(monkeypatch):
    data = {"subject": "", "text": None}
    form, _, validator = _make_form(monkeypatch, data)

    result = form.clean()

    assert result == data
    validator.assert_not_called()
    form.add_error.assert_not_called()

def test_V2_186_BB_03_subject_invalid_text_valid(monkeypatch):
    data = {"subject": "Bad {x}", "text": "Join {url}"}
    err = forms.ValidationError("Invalid subject")

    def _validate(value, placeholders, *, require_invitation_link):
        if not require_invitation_link:
            raise err

    form, _, validator = _make_form(monkeypatch, data, validate_side_effect=_validate)

    result = form.clean()

    assert result == data
    assert validator.call_count == 2
    form.add_error.assert_called_once_with("subject", err)

def test_V2_186_BB_04_subject_valid_text_invalid(monkeypatch):
    data = {"subject": "Hello", "text": "Missing link"}
    err = forms.ValidationError("Missing link")

    def _validate(value, placeholders, *, require_invitation_link):
        if require_invitation_link:
            raise err

    form, _, validator = _make_form(monkeypatch, data, validate_side_effect=_validate)

    result = form.clean()

    assert result == data
    assert validator.call_count == 2
    form.add_error.assert_called_once_with("text", err)

def test_V2_186_BB_05_both_invalid(monkeypatch):
    data = {"subject": "Bad1", "text": "Bad2"}
    err1 = forms.ValidationError("Bad subject")
    err2 = forms.ValidationError("Bad text")

    form, _, _ = _make_form(monkeypatch, data, validate_side_effect=[err1, err2])

    result = form.clean()

    assert result == data
    assert form.add_error.call_count == 2
    form.add_error.assert_any_call("subject", err1)
    form.add_error.assert_any_call("text", err2)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_form_bva(monkeypatch, cleaned_data):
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
    form, _, validator = _make_form_bva(monkeypatch, data)

    assert form.clean() == data
    validator.assert_not_called()

def test_V2_186_BB_07_subject_length_one_text_length_zero(monkeypatch):
    data = {"subject": "a", "text": ""}
    form, placeholders, validator = _make_form_bva(monkeypatch, data)

    assert form.clean() == data
    validator.assert_called_once_with("a", placeholders, require_invitation_link=False)

def test_V2_186_BB_08_subject_length_zero_text_length_one(monkeypatch):
    data = {"subject": "", "text": "b"}
    form, placeholders, validator = _make_form_bva(monkeypatch, data)

    assert form.clean() == data
    validator.assert_called_once_with("b", placeholders, require_invitation_link=True)
