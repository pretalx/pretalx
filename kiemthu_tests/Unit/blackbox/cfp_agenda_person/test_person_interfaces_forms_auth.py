import pytest
from django.core.cache import cache
from django.test import RequestFactory, override_settings

from pretalx.common.text.phrases import phrases
from pretalx.person.interfaces.forms.auth import (
    SpeakerLoginInfoForm,
    UserForm,
    get_client_ip,
)
from tests.factories import EventFactory, SpeakerFactory, UserFactory

RF = RequestFactory()


def _req(remote="10.0.0.1", xff=None):
    meta = {"REMOTE_ADDR": remote} if remote else {}
    if xff is not None:
        meta["HTTP_X_FORWARDED_FOR"] = xff
    request = RF.get("/", **meta)
    if not remote:
        request.META.pop("REMOTE_ADDR", None)
    return request


@pytest.mark.parametrize(
    "count, remote, xff, expected",
    [
        (0, "10.0.0.1", "1.1.1.1", "10.0.0.1"),
        (2, "10.0.0.1", "9.9.9.9, 1.1.1.1, 2.2.2.2", "1.1.1.1"),
        (1, "10.0.0.1", None, "10.0.0.1"),
        (-3, "10.0.0.1", "1.1.1.1", "10.0.0.1"),
        (3, "10.0.0.1", "1.1.1.1, 2.2.2.2", "10.0.0.1"),
        (0, "10.0.0.1", "1.1.1.1", "10.0.0.1"),
        (2, None, "1.1.1.1, 2.2.2.2", "1.1.1.1"),
        (-1, "10.0.0.1", "1.1.1.1", "10.0.0.1"),
        (1, None, "1.1.1.1, 2.2.2.2", "2.2.2.2"),
        (2, "10.0.0.1", "1.1.1.1", "10.0.0.1"),
        (2, None, "9.9.9.9, 1.1.1.1, 2.2.2.2", "1.1.1.1"),
    ],
    ids=[f"U193-BB-{i:02d}" for i in range(1, 12)],
)
def test_get_client_ip(count, remote, xff, expected):
    with override_settings(TRUSTED_PROXY_COUNT=count):
        assert get_client_ip(_req(remote, xff)) == expected


PW = "Correct1!"


@pytest.fixture
def speaker():
    user = UserFactory(email="a@x.org", password=PW)
    return SpeakerFactory(user=user)


def _login_form(speaker, **data):
    base = {"email": "a@x.org", "old_password": "", "password": "", "password_repeat": ""}
    form = SpeakerLoginInfoForm(data=base | data, speaker=speaker)
    form.is_valid()
    return form


@pytest.mark.django_db
def test_U219_BB_01(speaker):
    form = _login_form(speaker, email="b@x.org", old_password=PW)
    assert "old_password" not in form.errors
    assert form.cleaned_data["email"] == "b@x.org"


@pytest.mark.django_db
def test_U219_BB_02(speaker):
    form = _login_form(speaker, email="b@x.org", old_password="WrongPass1!")
    assert len(form.errors["old_password"]) == 1
    assert form.errors.as_data()["old_password"][0].code == "pw_current_wrong"


@pytest.mark.django_db
def test_U219_BB_03(speaker):
    form = _login_form(speaker, old_password=PW)
    assert "old_password" not in form.errors


@pytest.mark.django_db
@pytest.mark.parametrize(
    "data",
    [{"email": "b@x.org"}, {"password": "NewPass123!", "password_repeat": "NewPass123!"}],
    ids=["U219-BB-04", "U219-BB-05"],
)
def test_speaker_login_requires_old_password(speaker, data):
    form = _login_form(speaker, **data)
    error = form.errors.as_data()["old_password"][0]
    assert error.code == "pw_current_required"
    assert error.message == "Please enter your current password to change your login data."


def test_U381_BB_01():
    req = RF.get("/")
    form = UserForm(request=req, orga=True, hide_register=True, event=object(), success_url="/x")
    assert "keep_logged_in" in form.fields
    assert form.hide_register is True
    assert form.success_url == "/x"


def test_U381_BB_02():
    req = RF.get("/")
    form = UserForm(request=req)
    assert "keep_logged_in" not in form.fields
    assert form.is_registration is False
    assert form.request is req


KEY = "pretalx_login_8.8.8.8"


@pytest.mark.parametrize(
    "remote, before, after",
    [
        ("8.8.8.8", 10, 11),
        ("10.0.0.1", None, None),
        ("8.8.8.8", None, 1),
        ("8.8.8.8", 1, 2),
    ],
    ids=["U299-BB-01", "U299-BB-02", "U299-BB-03", "U299-BB-04"],
)
def test_increment_rate_limit(remote, before, after, mocker):
    cache.delete(KEY)
    if before is not None:
        cache.set(KEY, before, 300)
    spy = mocker.spy(cache, "set")
    form = UserForm(request=_req(remote))
    form._increment_rate_limit()
    assert cache.get(KEY) == after
    if remote == "10.0.0.1":
        assert form.ratelimit_key is None
    if before is None and after == 1:
        spy.assert_called_once_with(KEY, 1, 300)


def _register_form():
    form = UserForm(request=_req("8.8.8.8"))
    form.cleaned_data = {}
    return form


@pytest.mark.django_db
@pytest.mark.parametrize(
    "repeat, error_field",
    [("Abc12345!", None), ("Xyz12345!", "register_password_repeat")],
    ids=["U300-BB-01", "U300-BB-02"],
)
def test_clean_register_new_email(repeat, error_field):
    cache.delete(KEY)
    form = _register_form()
    data = {
        "register_password": "Abc12345!",
        "register_password_repeat": repeat,
        "register_email": "new@x.org",
    }
    assert form._clean_register(data) == data
    assert "register_email" not in form.errors
    if error_field:
        assert form.errors[error_field] == [str(phrases.base.passwords_differ)]
    else:
        assert not form.errors
        assert cache.get(KEY) is None


@pytest.mark.django_db
def test_U300_BB_03():
    UserFactory(email="Old@x.org")
    cache.set(KEY, 3, 300)
    form = _register_form()
    form._clean_register(
        {"register_password": "Abc12345!", "register_password_repeat": "Abc12345!",
         "register_email": "old@x.org"}
    )
    assert form.errors["register_email"] == [
        "We already have a user with that email address. Did you already register "
        "before and just need to log in?"
    ]
    assert cache.get(KEY) == 4
