from decimal import Decimal
from types import SimpleNamespace

import pytest
from django.core.exceptions import FieldFetchBlocked
from django.db import DatabaseError
from django.utils.safestring import mark_safe
from urlman import UrlString

from pretalx.common.exceptions import MailPlaceholderError
from pretalx.common.text.formatting import EmailAlternativeString
from pretalx.mail.domain import context as mail_context
from pretalx.mail.domain.context import (
    MailContext,
    _validate_safe_extra_context,
    get_mail_context,
)

pytestmark = pytest.mark.unit


class _DummyUrlString(UrlString):
    def __new__(cls, value, full_url):
        obj = str.__new__(cls, value)
        obj._full_url = full_url
        return obj

    def full(self):
        return self._full_url


class _DummySignal:
    def __init__(self, responses):
        self._responses = responses

    def send(self, sender):
        return self._responses


def test_mail_context_render_placeholder_caches_value():
    calls = []

    def render(args):
        calls.append(args)
        return f"hi {args['name']}"

    placeholder = SimpleNamespace(identifier="greeting", render=render)
    ctx = MailContext(
        context_args={"name": "Ada"},
        placeholders={"greeting": placeholder},
        values={},
    )

    first = ctx.render_placeholder(placeholder)
    second = ctx.render_placeholder(placeholder)

    assert first == "hi Ada"
    assert second == "hi Ada"
    assert calls == [{"name": "Ada"}]


@pytest.mark.parametrize("exc_cls", (FieldFetchBlocked, DatabaseError))
def test_mail_context_render_placeholder_reraises_db_errors(exc_cls):
    def render(_args):
        raise exc_cls("blocked")

    placeholder = SimpleNamespace(identifier="broken", render=render)
    ctx = MailContext(context_args={}, placeholders={"broken": placeholder}, values={})

    with pytest.raises(exc_cls):
        ctx.render_placeholder(placeholder)


def test_mail_context_render_placeholder_wraps_other_exceptions():
    def render(_args):
        raise ValueError("bad value")

    placeholder = SimpleNamespace(identifier="broken", render=render)
    ctx = MailContext(context_args={}, placeholders={"broken": placeholder}, values={})

    with pytest.raises(MailPlaceholderError, match="Placeholder 'broken' raised ValueError: bad value"):
        ctx.render_placeholder(placeholder)


def test_validate_safe_extra_context_accepts_empty_and_allowed_types():
    assert _validate_safe_extra_context(None) is None
    assert _validate_safe_extra_context({}) is None

    _validate_safe_extra_context(
        {
            "safe": mark_safe("ok"),
            "alt": EmailAlternativeString("plain", "<b>html</b>"),
            "url": _DummyUrlString("/path", "https://example.com/path"),
            "num_int": 1,
            "num_float": 1.5,
            "num_dec": Decimal("2.5"),
        }
    )


@pytest.mark.parametrize("bad_value", ("raw string", ["list"], object()))
def test_validate_safe_extra_context_rejects_untrusted_types(bad_value):
    with pytest.raises(TypeError, match="safe_extra_context\\['bad'\\] must be"):
        _validate_safe_extra_context({"bad": bad_value})


def test_get_mail_context_resolves_placeholders_slot_and_extra_context(monkeypatch):
    p_single = SimpleNamespace(
        identifier="event_name",
        required_context=("event",),
        account_required=False,
    )
    p_account = SimpleNamespace(
        identifier="account_link",
        required_context=("user",),
        account_required=True,
    )
    p_slot = SimpleNamespace(
        identifier="slot_room",
        required_context=("slot",),
        account_required=False,
    )
    p_missing = SimpleNamespace(
        identifier="needs_other",
        required_context=("missing_key",),
        account_required=False,
    )

    monkeypatch.setattr(
        mail_context,
        "register_mail_placeholders",
        _DummySignal([(None, p_single), (None, [p_account, p_slot, p_missing])]),
    )
    monkeypatch.setattr(mail_context, "recipient_account", lambda user: None)

    event = SimpleNamespace(name="Conf")
    slot = SimpleNamespace(start="10:00", room="Main")
    submission = SimpleNamespace(slot=slot)
    user = SimpleNamespace(email="a@example.org")
    url_val = _DummyUrlString("/talk", "https://example.com/talk")

    ctx = get_mail_context(
        safe_extra_context={"url": url_val, "count": 3},
        event=event,
        submission=submission,
        user=user,
        ignored=None,
    )

    assert ctx.context_args == {
        "event": event,
        "submission": submission,
        "slot": slot,
        "user": user,
    }
    assert ctx.placeholders == {"event_name": p_single, "slot_room": p_slot}
    assert ctx.context["account_link"] == ""
    assert ctx.context["url"] == "https://example.com/talk"
    assert ctx.context["count"] == 3


@pytest.mark.parametrize(
    ("slot", "expected_has_slot"),
    (
        (None, False),
        (SimpleNamespace(start=None, room="Main"), False),
        (SimpleNamespace(start="10:00", room=None), False),
    ),
)
def test_get_mail_context_skips_incomplete_submission_slot_and_keeps_account_links(
    monkeypatch, slot, expected_has_slot
):
    p_account = SimpleNamespace(
        identifier="account_link",
        required_context=("user",),
        account_required=True,
    )
    monkeypatch.setattr(
        mail_context,
        "register_mail_placeholders",
        _DummySignal([(None, [p_account])]),
    )
    monkeypatch.setattr(mail_context, "recipient_account", lambda user: user)

    submission = SimpleNamespace(slot=slot)
    user = SimpleNamespace(email="a@example.org")

    ctx = get_mail_context(submission=submission, user=user)

    assert ("slot" in ctx.context_args) is expected_has_slot
    assert "account_link" in ctx.placeholders
    assert "account_link" not in ctx.context


def test_get_mail_context_preserves_explicit_slot_and_handles_empty_kwargs(monkeypatch):
    monkeypatch.setattr(
        mail_context,
        "register_mail_placeholders",
        _DummySignal([]),
    )
    explicit_slot = SimpleNamespace(start=None, room=None)
    submission = SimpleNamespace(slot=SimpleNamespace(start="10:00", room="Main"))

    ctx = get_mail_context(submission=submission, slot=explicit_slot)

    assert ctx.context_args["slot"] is explicit_slot
    assert ctx.placeholders == {}
    assert ctx.context == {}
