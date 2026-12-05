# U188 (validate_attendee_signup_settings) — Bộ test Biên & Cận biên


import logging


import pytest


from django.core.exceptions import ValidationError


from pretalx.event.validators.event import (
    custom_domain_points_to_site,
    validate_attendee_signup_settings,
)


from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()


@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")


@pytest.fixture
def user(db):
    return UserFactory()


MOD = "pretalx.event.validators.event"


SITE = "pretalx.example.com"


def _resolver(mocker, mapping):
    def fake(host):
        result = mapping[host]
        if isinstance(result, Exception):
            raise result
        return result
    return mocker.patch(f"{MOD}._resolve_host", side_effect=fake)


@pytest.mark.parametrize('value', [{'signup_domains': []}, {'signup_domains': ['example.org']}], ids=['U188-BB-07', 'U188-BB-08'])
def test_validate_attendee_signup_settings_ok(value):
    assert validate_attendee_signup_settings(value) is None


@pytest.mark.parametrize('value, message, code', [({'signup_domains': ['example.org', 'not a domain']}, 'Enter a valid domain name.', None)], ids=['U188-BB-09'])
def test_validate_attendee_signup_settings_raises(value, message, code):
    with pytest.raises(ValidationError) as exc:
        validate_attendee_signup_settings(value)
    assert exc.value.messages == [message]
    if code:
        assert exc.value.code == code
