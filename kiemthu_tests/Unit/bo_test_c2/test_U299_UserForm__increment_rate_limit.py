# U299 (UserForm._increment_rate_limit) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.person.interfaces.forms import auth as auth_forms


pytestmark = pytest.mark.unit


def test_user_form_increment_rate_limit_without_key(monkeypatch):
    calls = []
    monkeypatch.setattr(
        auth_forms,
        "cache",
        SimpleNamespace(
            incr=lambda key: calls.append(("incr", key)),
            set=lambda key, val, timeout: calls.append(("set", key, val, timeout)),
        ),
    )
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    form.ratelimit_key = None

    form._increment_rate_limit()

    assert calls == []


def test_user_form_increment_rate_limit_increments_existing_key(monkeypatch):
    calls = []
    monkeypatch.setattr(
        auth_forms,
        "cache",
        SimpleNamespace(
            incr=lambda key: calls.append(("incr", key)),
            set=lambda key, val, timeout: calls.append(("set", key, val, timeout)),
        ),
    )
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    form.ratelimit_key = "rl:127.0.0.1"

    form._increment_rate_limit()

    assert calls == [("incr", "rl:127.0.0.1")]
