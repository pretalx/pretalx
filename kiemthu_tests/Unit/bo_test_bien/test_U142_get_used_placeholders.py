# U142 (get_used_placeholders) — Bộ test Biên
from types import SimpleNamespace as NS
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.mail.domain.placeholders import (
    BaseRichMailTextPlaceholder,
    TrustedPlainMailTextPlaceholder,
    get_used_placeholders,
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


E = NS(name="Conf")


@pytest.mark.parametrize('text, expected', [('Hello', set()), ('Hi {name}', {'name'})], ids=['U142-BB-08', 'U142-BB-09'])
def test_get_used_placeholders(text, expected):
    assert get_used_placeholders(text) == expected
