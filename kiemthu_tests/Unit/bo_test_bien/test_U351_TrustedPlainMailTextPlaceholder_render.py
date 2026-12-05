# U351 (TrustedPlainMailTextPlaceholder.render) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('args, func, context, expected', [([], lambda: 'x', {}, 'x'), (['event'], lambda event: 'y', {'event': E}, 'y')], ids=['U351-BB-04', 'U351-BB-05'])
def test_trusted_plain_render(args, func, context, expected):
    ph = TrustedPlainMailTextPlaceholder("name", args, func, "sample")
    assert ph.render(context) == expected
