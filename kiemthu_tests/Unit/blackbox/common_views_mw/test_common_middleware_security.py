import pytest
from django.core.exceptions import BadRequest
from django.http import HttpResponse
from django.test import RequestFactory
from django.urls import reverse

from pretalx.common.middleware.security import (
    RejectInvalidInputMiddleware,
    SessionValidityMiddleware,
)
from pretalx.common.security import SessionInvalidError, SessionReauthRequiredError
from tests.factories import EventFactory, UserFactory
from tests.utils import make_request

_rf = RequestFactory()


def test_U118_BB_01():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    assert mw.process_request(_rf.get("/democon/?q=abc")) is None


def test_U118_BB_02():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    req = _rf.post("/democon/", data={"name": "abc", "tags": ["a", "b"]})
    assert mw.process_request(req) is None


def test_U118_BB_03():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    req = _rf.post("/democon/", data={"name": "a\x00b"})
    assert mw.process_request(req) is None


def test_U118_BB_04():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    req = _rf.get("/democon/")
    req.path = "/democon/\x00/"
    with pytest.raises(BadRequest, match="Invalid characters in input."):
        mw.process_request(req)


@pytest.mark.parametrize(
    "query_string",
    ["a=1&b=x%00y", "q=a\x00b", "q=%00"],
    ids=["U118-BB-05", "U118-BB-06", "U118-BB-09"],
)
def test_reject_invalid_query_string(query_string):
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    req = _rf.get("/democon/")
    req.META["QUERY_STRING"] = query_string
    with pytest.raises(BadRequest, match="Invalid characters in input."):
        mw.process_request(req)


@pytest.mark.parametrize(
    "post_data",
    [{"name": "a\x00b"}, {"na\x00me": "x"}],
    ids=["U118-BB-07", "U118-BB-08"],
)
def test_reject_invalid_urlencoded_post(post_data):
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    from urllib.parse import urlencode

    req = _rf.post(
        "/democon/",
        data=urlencode(post_data),
        content_type="application/x-www-form-urlencoded",
    )
    with pytest.raises(BadRequest, match="Invalid characters in input."):
        mw.process_request(req)


def test_U118_BB_10():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    for qs in ("q=%0", "q=%01"):
        req = _rf.get("/")
        req.META["QUERY_STRING"] = qs
        assert mw.process_request(req) is None


@pytest.mark.django_db
def test_U328_BB_01(mocker):
    user = UserFactory()
    req = make_request(None, user=user, path="/orga/event/", is_orga_url=True)
    mocker.patch("pretalx.common.middleware.security.assert_session_valid")
    get_resp = mocker.Mock(return_value=HttpResponse(status=200))
    resp = SessionValidityMiddleware(get_resp)(req)
    get_resp.assert_called_once_with(req)
    assert resp.status_code == 200


@pytest.mark.django_db
def test_U328_BB_02(mocker):
    user = UserFactory()
    req = make_request(None, user=user, path="/orga/event/", is_orga_url=True)
    mocker.patch(
        "pretalx.common.middleware.security.assert_session_valid",
        side_effect=SessionInvalidError(),
    )
    mock_logout = mocker.patch("pretalx.common.middleware.security.logout")
    get_resp = mocker.Mock()
    resp = SessionValidityMiddleware(get_resp)(req)
    mock_logout.assert_called_once_with(req)
    get_resp.assert_not_called()
    assert resp.status_code == 302
    assert "next=/orga/event/" in resp["Location"] or "next=%2Forga%2Fevent%2F" in resp["Location"]


@pytest.mark.django_db
def test_U328_BB_03(mocker):
    user = UserFactory()
    req = make_request(None, user=user, path="/orga/event/", is_orga_url=True)
    mocker.patch(
        "pretalx.common.middleware.security.assert_session_valid",
        side_effect=SessionReauthRequiredError(),
    )
    get_resp = mocker.Mock()
    resp = SessionValidityMiddleware(get_resp)(req)
    get_resp.assert_not_called()
    assert resp.status_code == 302
    assert resp["Location"] == f"{reverse('orga:user.reauth')}?next=/orga/event/"


@pytest.mark.django_db
def test_U329_BB_01():
    event = EventFactory(slug="democon")
    req = make_request(event)
    assert SessionValidityMiddleware.login_url(req) == str(event.orga_urls.login)


def test_U329_BB_02():
    req = make_request(None)
    assert SessionValidityMiddleware.login_url(req) == reverse("orga:login")


def test_U329_BB_03():
    req = _rf.get("/")
    assert SessionValidityMiddleware.login_url(req) == "/orga/login/"
