# U299 (UserForm._increment_rate_limit) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('remote, before, after', [('8.8.8.8', None, 1), ('8.8.8.8', 1, 2)], ids=['U299-BB-03', 'U299-BB-04'])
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
