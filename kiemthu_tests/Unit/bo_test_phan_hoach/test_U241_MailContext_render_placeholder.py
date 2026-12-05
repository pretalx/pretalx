# U241 (MailContext.render_placeholder) — Bộ test Phân hoạch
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


def test_U241_BB_01():
    ph = Mock(identifier="name")
    assert _ctx({"name": "X"}).render_placeholder(ph) == "X"
    ph.render.assert_not_called()


def test_U241_BB_02():
    ctx, ph = _ctx(), Mock(identifier="event_name")
    ph.render.return_value = "Conf"
    assert ctx.render_placeholder(ph) == "Conf"
    assert ctx.cache["event_name"] == "Conf"
    ph.render.assert_called_once_with(ctx.context_args)


def test_U241_BB_03():
    ctx, ph = _ctx(), Mock(identifier="x")
    err = DatabaseError("db")
    ph.render.side_effect = err
    with pytest.raises(DatabaseError) as exc:
        ctx.render_placeholder(ph)
    assert exc.value is err
    assert "x" not in ctx.cache


def test_U241_BB_04():
    ctx, ph = _ctx(), Mock(identifier="x")
    ph.render.side_effect = ValueError("bad")
    with pytest.raises(MailPlaceholderError, match="Placeholder 'x' raised ValueError: bad") as exc:
        ctx.render_placeholder(ph)
    assert isinstance(exc.value.__cause__, ValueError)
    assert "x" not in ctx.cache
