# U142 (get_used_placeholders) — Bộ test Cận biên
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


@pytest.mark.parametrize('text, expected', [('{a} {b} {a} {}', {'a', 'b'})], ids=['U142-BB-10'])
def test_get_used_placeholders(text, expected):
    assert get_used_placeholders(text) == expected
