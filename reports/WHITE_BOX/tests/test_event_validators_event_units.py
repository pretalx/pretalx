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


def test_custom_domain_points_to_site_short_circuits(settings):
    assert event_validators.custom_domain_points_to_site("") is True
    assert event_validators.custom_domain_points_to_site(None) is True

    settings.SITE_HOST = ""
    assert (
        event_validators.custom_domain_points_to_site("https://custom.example.com")
        is True
    )


def test_custom_domain_points_to_site_handles_unresolvable_custom_host(
    settings, monkeypatch
):
    settings.SITE_HOST = "pretalx.example.com"

    def fake_resolve(host):
        raise OSError("dns failure")

    monkeypatch.setattr(event_validators, "_resolve_host", fake_resolve)

    assert (
        event_validators.custom_domain_points_to_site("https://custom.example.com:8443")
        is True
    )


def test_custom_domain_points_to_site_handles_unresolvable_site_host(
    settings, monkeypatch
):
    settings.SITE_HOST = "pretalx.example.com"

    def fake_resolve(host):
        if host == "custom.example.com":
            return ("custom.example.com", {"1.2.3.4"})
        raise OSError("site dns failure")

    monkeypatch.setattr(event_validators, "_resolve_host", fake_resolve)

    assert (
        event_validators.custom_domain_points_to_site("https://custom.example.com")
        is True
    )


@pytest.mark.parametrize(
    ("custom_resolution", "site_resolution", "expected"),
    (
        (("site.example.com", {"1.1.1.1"}), ("site.example.com", {"2.2.2.2"}), True),
        (("a.example.com", {"1.1.1.1", "2.2.2.2"}), ("b.example.com", {"2.2.2.2"}), True),
        (("a.example.com", {"1.1.1.1"}), ("b.example.com", {"2.2.2.2"}), False),
    ),
)
def test_custom_domain_points_to_site_compares_canonical_and_ips(
    settings, monkeypatch, custom_resolution, site_resolution, expected
):
    settings.SITE_HOST = "pretalx.example.com"
    monkeypatch.setattr(event_validators, "_resolve_host", lambda host: site_resolution)

    assert (
        event_validators.custom_domain_points_to_site(
            "https://custom.example.com", custom_resolution=custom_resolution
        )
        is expected
    )
