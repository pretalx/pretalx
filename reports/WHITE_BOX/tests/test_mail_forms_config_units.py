from types import SimpleNamespace

import pytest

from pretalx.common.forms.mixins import ReadOnlyFlag
from pretalx.mail.interfaces.forms.config import (
    ENCRYPTED_PASSWORD_PLACEHOLDER,
    MailSettingsForm,
)

pytestmark = pytest.mark.unit


def _make_settings_form(monkeypatch, *, initial_password=None):
    def fake_super_init(self, *args, **kwargs):
        self.fields = {
            "smtp_password": SimpleNamespace(initial=initial_password),
            "smtp_host": SimpleNamespace(error_messages={"required": "Host required"}),
        }
        self._errors = {}

    monkeypatch.setattr(ReadOnlyFlag, "__init__", fake_super_init)
    return MailSettingsForm()


@pytest.mark.parametrize(
    ("initial_password", "expected_stored", "expected_initial"),
    (
        (None, "", None),
        ("", "", ""),
        ("secret", "secret", ENCRYPTED_PASSWORD_PLACEHOLDER),
    ),
)
def test_mail_settings_form_init_masks_stored_password(
    monkeypatch, initial_password, expected_stored, expected_initial
):
    form = _make_settings_form(monkeypatch, initial_password=initial_password)

    assert form.stored_password == expected_stored
    assert form.fields["smtp_password"].initial == expected_initial


def test_mail_settings_form_clean_restores_password_and_skips_when_not_custom(
    monkeypatch,
):
    form = _make_settings_form(monkeypatch, initial_password="stored")
    form.cleaned_data = {
        "smtp_password": ENCRYPTED_PASSWORD_PLACEHOLDER,
        "smtp_username": "",
        "smtp_use_custom": False,
    }

    result = form.clean()

    assert result["smtp_password"] == "stored"


def test_mail_settings_form_clean_restores_empty_password_when_username_present(
    monkeypatch,
):
    form = _make_settings_form(monkeypatch, initial_password="stored")
    form.cleaned_data = {
        "smtp_password": "",
        "smtp_username": "user",
        "smtp_use_custom": False,
    }

    result = form.clean()

    assert result["smtp_password"] == "stored"


def test_mail_settings_form_clean_reports_missing_host_mail_from_and_both_tls_ssl(
    monkeypatch,
):
    form = _make_settings_form(monkeypatch, initial_password="stored")
    errors = []
    monkeypatch.setattr(form, "add_error", lambda field, err: errors.append((field, err)))
    form.cleaned_data = {
        "smtp_password": "new",
        "smtp_username": "user",
        "smtp_use_custom": True,
        "smtp_host": "",
        "mail_from": "",
        "smtp_use_tls": True,
        "smtp_use_ssl": True,
    }

    form.clean()

    assert [field for field, _ in errors] == [
        "smtp_host",
        "mail_from",
        "smtp_use_tls",
    ]


def test_mail_settings_form_clean_requires_encryption_for_non_localhost(monkeypatch):
    form = _make_settings_form(monkeypatch)
    errors = []
    monkeypatch.setattr(form, "add_error", lambda field, err: errors.append((field, err)))
    form.cleaned_data = {
        "smtp_password": "new",
        "smtp_username": "",
        "smtp_use_custom": True,
        "smtp_host": "smtp.example.com",
        "mail_from": "noreply@example.com",
        "smtp_use_tls": False,
        "smtp_use_ssl": False,
    }

    form.clean()

    assert [field for field, _ in errors] == ["smtp_host"]


@pytest.mark.parametrize(
    ("host", "use_tls", "use_ssl"),
    (
        ("localhost", False, False),
        ("smtp.example.com", True, False),
        ("smtp.example.com", False, True),
    ),
)
def test_mail_settings_form_clean_allows_localhost_or_encrypted_remote(
    monkeypatch, host, use_tls, use_ssl
):
    form = _make_settings_form(monkeypatch)
    errors = []
    monkeypatch.setattr(form, "add_error", lambda field, err: errors.append((field, err)))
    form.cleaned_data = {
        "smtp_password": "",
        "smtp_username": "",
        "smtp_use_custom": True,
        "smtp_host": host,
        "mail_from": "noreply@example.com",
        "smtp_use_tls": use_tls,
        "smtp_use_ssl": use_ssl,
    }

    form.clean()

    assert errors == []
