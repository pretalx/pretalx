# U188 (validate_attendee_signup_settings) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators import event as event_validators


pytestmark = pytest.mark.unit


def test_validate_attendee_signup_settings_accepts_none_and_valid_domains(monkeypatch):
    validated = []
    monkeypatch.setattr(
        event_validators, "validate_domain_name", lambda d: validated.append(d)
    )

    assert event_validators.validate_attendee_signup_settings(None) is None
    assert event_validators.validate_attendee_signup_settings({}) is None
    event_validators.validate_attendee_signup_settings(
        {"signup_domains": ["example.com", "sub.example.org"]}
    )
    assert validated == ["example.com", "sub.example.org"]


@pytest.mark.parametrize(
    ("value", "code"),
    (
        ("invalid", "not_dict"),
        ({"signup_domains": "example.com"}, "domains_not_list"),
    ),
)
def test_validate_attendee_signup_settings_rejects_invalid_types(value, code):
    with pytest.raises(ValidationError) as exc_info:
        event_validators.validate_attendee_signup_settings(value)

    assert exc_info.value.code == code
