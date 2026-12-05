# U242 (_validate_safe_extra_context) — Bộ test Biên & Cận biên


from decimal import Decimal


from types import SimpleNamespace as NS


from unittest.mock import Mock


import pytest


from django.db import DatabaseError


from django.utils.safestring import SafeString, mark_safe


from urlman import UrlString


from pretalx.common.exceptions import MailPlaceholderError


from pretalx.event.models import Event


from pretalx.mail.domain.context import (
    MailContext,
    _validate_safe_extra_context,
    get_mail_context,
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


MOD = "pretalx.mail.domain.context"


def _ctx(cache=None):
    ctx = MailContext(context_args={"event": "E"}, placeholders={}, values={})
    ctx.cache.update(cache or {})
    return ctx


def _ph(identifier, required=(), account=False):
    return NS(identifier=identifier, required_context=list(required), account_required=account)


def _patch_signal(mocker, placeholders, account=None):
    mocker.patch(f"{MOD}.register_mail_placeholders.send", return_value=[(None, placeholders)])
    mocker.patch(f"{MOD}.recipient_account", return_value=account)


class _Url(UrlString):
    def full(self, *args, **kwargs):
        return "https://x/y"


@pytest.mark.parametrize('value', [{'a': Decimal('1.5')}], ids=['U242-BB-06'])
def test_validate_safe_extra_context_ok(value):
    if value == "VALID":
        value = {"a": mark_safe("x"), "b": 3, "c": 1.5, "d": Decimal("2"),
                 "e": Event(slug="conf").urls.base}
    assert _validate_safe_extra_context(value) is None


def test_U242_BB_05():
    assert _validate_safe_extra_context(None) is None
    assert _validate_safe_extra_context({}) is None


@pytest.mark.parametrize('value, fragments', [({'a': mark_safe('x'), 'b': 'plain'}, ["safe_extra_context['b']", "got 'str'"])], ids=['U242-BB-07'])
def test_validate_safe_extra_context_raises(value, fragments):
    with pytest.raises(TypeError) as exc:
        _validate_safe_extra_context(value)
    for fragment in fragments:
        assert fragment in str(exc.value)
