# U300 (UserForm._clean_register) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.person.interfaces.forms import auth as auth_forms


pytestmark = pytest.mark.unit


def test_user_form_clean_register_valid_passwords_and_unique_email(monkeypatch):
    monkeypatch.setattr(auth_forms, "validate_email_unique", lambda email: None)
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    added_errors = []
    increments = []
    form.add_error = lambda field, error: added_errors.append((field, error))
    form._increment_rate_limit = lambda: increments.append(True)

    data = {
        "register_email": "new@example.com",
        "register_password": "secret",
        "register_password_repeat": "secret",
    }

    assert form._clean_register(data) == data
    assert added_errors == []
    assert increments == []


def test_user_form_clean_register_mismatched_passwords_and_duplicate_email(monkeypatch):
    def raise_duplicate(email):
        raise ValidationError("duplicate")

    monkeypatch.setattr(auth_forms, "validate_email_unique", raise_duplicate)
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    added_errors = []
    increments = []
    form.add_error = lambda field, error: added_errors.append((field, error))
    form._increment_rate_limit = lambda: increments.append(True)

    data = {
        "register_email": "taken@example.com",
        "register_password": "secret",
        "register_password_repeat": "different",
    }

    result = form._clean_register(data)

    assert result == data
    assert increments == [True]
    assert [field for field, _ in added_errors] == [
        "register_password_repeat",
        "register_email",
    ]
