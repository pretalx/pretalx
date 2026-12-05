# U018 (get_mail_context) — Bộ test Phân hoạch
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


def test_U018_BB_01(mocker):
    _patch_signal(mocker, [_ph("event_name", ["event"])])
    E, slot = NS(), NS(start="2026-06-10 10:00", room="R")
    sub = NS(slot=slot)
    ctx = get_mail_context(event=E, submission=sub)
    assert ctx.context_args == {"event": E, "submission": sub, "slot": slot}
    assert "event_name" in ctx.placeholders
    assert ctx.context == {}


def test_U018_BB_02(mocker):
    _patch_signal(mocker, [_ph("login_link", ["user"], account=True)], account=None)
    E, u, sub = NS(), NS(), NS(slot=NS(start=None, room=None))
    ctx = get_mail_context(event=E, submission=sub, user=u, slot=None,
                           safe_extra_context={"count": 3, "msg": mark_safe("<b>x</b>")})
    assert ctx.context_args == {"event": E, "submission": sub, "user": u}
    assert ctx.context == {"login_link": "", "count": 3, "msg": "<b>x</b>"}
    assert "login_link" not in ctx.placeholders


def test_U018_BB_03(mocker):
    _patch_signal(mocker, [_ph("room_x", ["room"]), _ph("login_link", ["user"], account=True)],
                  account=NS())
    E, u, s2 = NS(), NS(), NS(start="t", room="R2")
    sub = NS(slot=NS(start="t", room="R"))
    ctx = get_mail_context(event=E, submission=sub, slot=s2, user=u,
                           safe_extra_context={"link": _Url("/y")})
    assert isinstance(ctx.context["link"], SafeString)
    assert ctx.context["link"] == "https://x/y"
    assert ctx.context_args["slot"] is s2
    assert "room_x" not in ctx.placeholders
    assert "login_link" in ctx.placeholders
    assert "login_link" not in ctx.context


def test_U018_BB_04():
    with pytest.raises(TypeError, match=r"safe_extra_context\['name'\] must be a SafeString.*got 'str'"):
        get_mail_context(event=NS(), safe_extra_context={"name": "plain"})
