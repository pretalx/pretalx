# U193 (get_client_ip) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('count, remote, xff, expected', [(0, '10.0.0.1', '1.1.1.1', '10.0.0.1'), (2, None, '1.1.1.1, 2.2.2.2', '1.1.1.1'), (-1, '10.0.0.1', '1.1.1.1', '10.0.0.1'), (1, None, '1.1.1.1, 2.2.2.2', '2.2.2.2'), (2, '10.0.0.1', '1.1.1.1', '10.0.0.1'), (2, None, '9.9.9.9, 1.1.1.1, 2.2.2.2', '1.1.1.1')], ids=['U193-BB-06', 'U193-BB-07', 'U193-BB-08', 'U193-BB-09', 'U193-BB-10', 'U193-BB-11'])
def test_get_client_ip(count, remote, xff, expected):
    with override_settings(TRUSTED_PROXY_COUNT=count):
        assert get_client_ip(_req(remote, xff)) == expected
