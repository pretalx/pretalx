# U381 (UserForm.__init__) — Bộ test Phân hoạch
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
