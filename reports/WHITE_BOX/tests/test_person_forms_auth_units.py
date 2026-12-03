from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory

from pretalx.person.interfaces.forms import auth as auth_forms

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("trusted_proxy_count", "forwarded_for", "remote_addr", "expected"),
    (
        (0, "1.1.1.1, 2.2.2.2", "9.9.9.9", "9.9.9.9"),
        (1, None, "9.9.9.9", "9.9.9.9"),
        (2, "1.1.1.1", "9.9.9.9", "9.9.9.9"),
        (2, "1.1.1.1, 2.2.2.2, 3.3.3.3", "9.9.9.9", "2.2.2.2"),
    ),
)
def test_get_client_ip_branches(
    settings, trusted_proxy_count, forwarded_for, remote_addr, expected
):
    settings.TRUSTED_PROXY_COUNT = trusted_proxy_count
    headers = {"REMOTE_ADDR": remote_addr}
    if forwarded_for is not None:
        headers["HTTP_X_FORWARDED_FOR"] = forwarded_for
    request = RequestFactory().get("/", **headers)

    assert auth_forms.get_client_ip(request) == expected


@pytest.mark.parametrize(
    ("changed_data", "cleaned", "existing_errors", "expect_error"),
    (
        ([], {}, {}, False),
        (["email"], {"old_password": "secret"}, {}, False),
        (["email"], {}, {"old_password": ["already invalid"]}, False),
        (["email"], {}, {}, True),
        ([], {"password": "new-password"}, {}, True),
    ),
)
def test_speaker_login_info_form_clean(
    monkeypatch, changed_data, cleaned, existing_errors, expect_error
):
    monkeypatch.setattr(
        auth_forms.LoginInfoForm, "clean", lambda self: dict(cleaned)
    )
    form = auth_forms.SpeakerLoginInfoForm.__new__(auth_forms.SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = changed_data
    form._errors = dict(existing_errors)
    added_errors = []
    form.add_error = lambda field, error: added_errors.append((field, error))

    result = form.clean()

    assert result == cleaned
    if expect_error:
        assert len(added_errors) == 1
        assert added_errors[0][0] == "old_password"
        assert added_errors[0][1].code == "pw_current_required"
    else:
        assert added_errors == []


@pytest.mark.parametrize("orga", (False, True))
def test_user_form_init_handles_keep_logged_in_and_event_kwarg(orga):
    request = RequestFactory().get("/")
    form = auth_forms.UserForm(
        request=request,
        hide_login=True,
        hide_register=True,
        no_buttons=True,
        password_reset_link="/reset/",
        success_url="/done/",
        orga=orga,
        event=SimpleNamespace(pk=1),
    )

    assert form.request is request
    assert form.is_registration is False
    assert form.hide_login is True
    assert form.hide_register is True
    assert form.no_buttons is True
    assert form.password_reset_link == "/reset/"
    assert form.success_url == "/done/"
    assert ("keep_logged_in" in form.fields) is orga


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


def test_user_form_increment_rate_limit_sets_initial_key_on_value_error(monkeypatch):
    calls = []

    def fake_incr(key):
        raise ValueError("missing")

    monkeypatch.setattr(
        auth_forms,
        "cache",
        SimpleNamespace(
            incr=fake_incr,
            set=lambda key, val, timeout: calls.append(("set", key, val, timeout)),
        ),
    )
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    form.ratelimit_key = "rl:127.0.0.1"

    form._increment_rate_limit()

    assert calls == [("set", "rl:127.0.0.1", 1, auth_forms.LOGIN_RATE_LIMIT_WINDOW)]


def test_user_form_clean_register_valid_passwords_and_unique_email(monkeypatch):
    monkeypatch.setattr(auth_forms, "validate_email_unique", lambda email: None)
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    added_errors = []
    increments = []
    form.add_error = lambda field, error: added_errors.append((field, error))
    form._increment_rate_limit = lambda: increments.append(True)

    data = {
        "register_email": "new@example.com",
        "register_password": "secret",
        "register_password_repeat": "secret",
    }

    assert form._clean_register(data) == data
    assert added_errors == []
    assert increments == []


def test_user_form_clean_register_mismatched_passwords_and_duplicate_email(monkeypatch):
    def raise_duplicate(email):
        raise ValidationError("duplicate")

    monkeypatch.setattr(auth_forms, "validate_email_unique", raise_duplicate)
    form = auth_forms.UserForm.__new__(auth_forms.UserForm)
    added_errors = []
    increments = []
    form.add_error = lambda field, error: added_errors.append((field, error))
    form._increment_rate_limit = lambda: increments.append(True)

    data = {
        "register_email": "taken@example.com",
        "register_password": "secret",
        "register_password_repeat": "different",
    }

    result = form._clean_register(data)

    assert result == data
    assert increments == [True]
    assert [field for field, _ in added_errors] == [
        "register_password_repeat",
        "register_email",
    ]
