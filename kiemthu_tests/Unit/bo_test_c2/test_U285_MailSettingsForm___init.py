# U285 (MailSettingsForm.__init__) — Bộ test Hộp trắng (C2)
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
