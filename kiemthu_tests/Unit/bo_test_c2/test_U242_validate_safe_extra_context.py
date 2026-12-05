# U242 (_validate_safe_extra_context) — Bộ test Hộp trắng (C2)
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
