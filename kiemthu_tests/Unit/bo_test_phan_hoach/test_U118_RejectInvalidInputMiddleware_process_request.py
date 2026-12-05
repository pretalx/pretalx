# U118 (RejectInvalidInputMiddleware.process_request) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('query_string', ['a=1&b=x%00y', 'q=a\x00b'], ids=['U118-BB-05', 'U118-BB-06'])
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
