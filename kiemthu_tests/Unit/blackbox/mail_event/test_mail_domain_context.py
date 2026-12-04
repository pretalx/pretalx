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

MOD = "pretalx.mail.domain.context"


def _ctx(cache=None):
    ctx = MailContext(context_args={"event": "E"}, placeholders={}, values={})
    ctx.cache.update(cache or {})
    return ctx


def _ph(identifier, required=(), account=False):
    return NS(identifier=identifier, required_context=list(required), account_required=account)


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


def _patch_signal(mocker, placeholders, account=None):
    mocker.patch(f"{MOD}.register_mail_placeholders.send", return_value=[(None, placeholders)])
    mocker.patch(f"{MOD}.recipient_account", return_value=account)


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


class _Url(UrlString):
    def full(self, *args, **kwargs):
        return "https://x/y"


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


@pytest.mark.parametrize(
    "value",
    [
        None,
        "VALID",
        {"a": Decimal("1.5")},
    ],
    ids=["U242-BB-01", "U242-BB-02", "U242-BB-06"],
)
def test_validate_safe_extra_context_ok(value):
    if value == "VALID":
        value = {"a": mark_safe("x"), "b": 3, "c": 1.5, "d": Decimal("2"),
                 "e": Event(slug="conf").urls.base}
    assert _validate_safe_extra_context(value) is None


def test_U242_BB_05():
    assert _validate_safe_extra_context(None) is None
    assert _validate_safe_extra_context({}) is None


@pytest.mark.parametrize(
    "value, fragments",
    [
        ({"a": None}, ["got 'NoneType'"]),
        pytest.param({"flag": True}, [], marks=pytest.mark.xfail(
            reason="NGHI LỖI: bool lọt qua kiểm tra numeric (bool là lớp con int)", strict=True)),
        ({"a": mark_safe("x"), "b": "plain"}, ["safe_extra_context['b']", "got 'str'"]),
    ],
    ids=["U242-BB-03", "U242-BB-04", "U242-BB-07"],
)
def test_validate_safe_extra_context_raises(value, fragments):
    with pytest.raises(TypeError) as exc:
        _validate_safe_extra_context(value)
    for fragment in fragments:
        assert fragment in str(exc.value)
