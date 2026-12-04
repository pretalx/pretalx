import datetime as dt
from urllib.parse import quote

import pytest
from django.contrib.auth.models import AnonymousUser
from django.urls import reverse
from django.utils.timezone import now
from freezegun import freeze_time

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.auth import RecoverView, VerifyView
from tests.factories import UserFactory
from tests.utils import make_request, make_view

MOD = "pretalx.orga.views.auth"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "nxt, expected",
    [("/orga/event/demo/", "/orga/event/demo/"), ("", None)],
    ids=["U288-BB-01", "U288-BB-02"],
)
def test_verify_success_url_same_user(event, nxt, expected):
    u = UserFactory()
    request = make_request(event, user=u)
    request.session["verification_next"] = nxt
    result = make_view(VerifyView, request).get_success_url(u)
    assert result == (expected or reverse("orga:event.list"))
    assert "verification_next" not in request.session


@pytest.mark.django_db
def test_U288_BB_03(event):
    u = UserFactory()
    request = make_request(event, user=AnonymousUser())
    request.session["verification_next"] = "/x/"
    result = make_view(VerifyView, request).get_success_url(u)
    assert result == reverse("orga:login") + "?next=" + quote(reverse("orga:event.list"))
    assert request.session["verification_next"] == "/x/"


def dispatch(event, token):
    request = make_request(event)
    view = make_view(RecoverView, request, token=token)
    view.user = None
    view.args = ()
    return view, view.dispatch(request, token=token)


def make_user(delta):
    return UserFactory(pw_reset_token="abc", pw_reset_time=now() - delta)


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
@pytest.mark.parametrize(
    "delta",
    [dt.timedelta(hours=1), dt.timedelta(days=1), dt.timedelta(days=1) - dt.timedelta(seconds=1)],
    ids=["U368-BB-01", "U368-BB-04", "U368-BB-05"],
)
def test_recover_valid(event, delta):
    u = make_user(delta)
    view, response = dispatch(event, "abc")
    assert view.user == u
    assert response.status_code == 200


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
@pytest.mark.parametrize(
    "delta, token",
    [(dt.timedelta(hours=1), "zzz"), (dt.timedelta(days=2), "abc"),
     (dt.timedelta(days=1, seconds=1), "abc")],
    ids=["U368-BB-02", "U368-BB-03", "U368-BB-06"],
)
def test_recover_invalid(event, mocker, delta, token):
    make_user(delta)
    messages = mocker.patch(f"{MOD}.messages")
    __, response = dispatch(event, token)
    assert messages.error.call_args.args[1] == phrases.cfp.auth_reset_fail
    assert response.status_code == 302
    assert response.url == reverse("orga:auth.reset")
