# U165 (custom_domain_points_to_site) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators import event as event_validators


pytestmark = pytest.mark.unit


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
