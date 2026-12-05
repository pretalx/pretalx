# U351 (TrustedPlainMailTextPlaceholder.render) — Bộ test Biên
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


@pytest.mark.parametrize('args, func, context, expected', [([], lambda: 'x', {}, 'x')], ids=['U351-BB-04'])
def test_trusted_plain_render(args, func, context, expected):
    ph = TrustedPlainMailTextPlaceholder("name", args, func, "sample")
    assert ph.render(context) == expected
