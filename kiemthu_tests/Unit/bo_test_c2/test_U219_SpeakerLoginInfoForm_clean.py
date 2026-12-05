# U219 (SpeakerLoginInfoForm.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.person.interfaces.forms import auth as auth_forms


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("changed_data", "cleaned", "existing_errors", "expect_error"),
    (
        ([], {}, {}, False),
        (["email"], {"old_password": "secret"}, {}, False),
        (["email"], {}, {"old_password": ["already invalid"]}, False),
        (["email"], {}, {}, True),
        ([], {"password": "new-password"}, {}, True),
    ),
)
def test_speaker_login_info_form_clean(
    monkeypatch, changed_data, cleaned, existing_errors, expect_error
):
    monkeypatch.setattr(
        auth_forms.LoginInfoForm, "clean", lambda self: dict(cleaned)
    )
    form = auth_forms.SpeakerLoginInfoForm.__new__(auth_forms.SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = changed_data
    form._errors = dict(existing_errors)
    added_errors = []
    form.add_error = lambda field, error: added_errors.append((field, error))

    result = form.clean()

    assert result == cleaned
    if expect_error:
        assert len(added_errors) == 1
        assert added_errors[0][0] == "old_password"
        assert added_errors[0][1].code == "pw_current_required"
    else:
        assert added_errors == []
