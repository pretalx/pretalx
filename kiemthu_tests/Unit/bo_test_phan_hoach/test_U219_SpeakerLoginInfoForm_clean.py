# U219 (SpeakerLoginInfoForm.clean) — Bộ test Phân hoạch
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
