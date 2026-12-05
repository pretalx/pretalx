# U300 (UserForm._clean_register) — Bộ test Phân hoạch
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

KEY = "pretalx_login_8.8.8.8"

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
