# U241 (MailContext.render_placeholder) — Bộ test Hộp trắng (C2)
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
