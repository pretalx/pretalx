# V2-123 (UserForm.clean) — Bộ test Hộp trắng (C2)
from unittest.mock import MagicMock
import pytest
from django import forms
from django.core.exceptions import ValidationError

from pretalx.person.interfaces.forms.auth import UserForm

pytestmark = pytest.mark.unit


def _make_form(monkeypatch, cleaned_data, rate_limited=False):
    monkeypatch.setattr(forms.Form, "clean", lambda self: dict(cleaned_data))
    form = UserForm()
    form._is_rate_limited = MagicMock(return_value=rate_limited)
    form._clean_login = MagicMock(return_value={"flow": "login"})
    form._clean_register = MagicMock(return_value={"flow": "register"})
    return form


def test_c2_missing_both_login_and_register(monkeypatch):
    """Phủ nhánh L409→L410 (Đúng)."""
    form = _make_form(monkeypatch, {}, rate_limited=False)
    with pytest.raises(ValidationError) as exc:
        form.clean()
    assert str(form.FIELDS_ERROR) in str(exc.value)


def test_c2_rate_limited(monkeypatch):
    """Phủ nhánh L409→L412 (Sai) và L412→L413 (Đúng)."""
    form = _make_form(
        monkeypatch,
        {"login_email": "a@b.c", "login_password": "pw"},
        rate_limited=True,
    )
    with pytest.raises(ValidationError) as exc:
        form.clean()
    assert exc.value.code == "rate_limit"


def test_c2_login_branch(monkeypatch):
    """Phủ nhánh L409→L412 (Sai), L412→L415 (Sai), L415→L416 (Đúng)."""
    form = _make_form(
        monkeypatch,
        {"login_email": "a@b.c", "login_password": "pw"},
        rate_limited=False,
    )
    assert form.clean() == {"flow": "login"}
    assert form.is_registration is False
    form._clean_login.assert_called_once()


def test_c2_register_branch(monkeypatch):
    """Phủ nhánh L409→L412 (Sai), L412→L415 (Sai), L415→L418 (Sai)."""
    form = _make_form(
        monkeypatch,
        {
            "register_email": "u@e.c",
            "register_password": "pw",
            "register_name": "Name",
        },
        rate_limited=False,
    )
    assert form.clean() == {"flow": "register"}
    assert form.is_registration is True
    form._clean_register.assert_called_once()
