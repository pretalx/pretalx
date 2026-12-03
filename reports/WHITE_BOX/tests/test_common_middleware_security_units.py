from types import SimpleNamespace

import pytest
from django.core.exceptions import BadRequest
from django.http import HttpResponse
from django.test import RequestFactory

from pretalx.common.middleware import security as security_mod

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("path", "query_string"),
    (
        ("/hello\x00world", ""),
        ("/hello", "a=1\x002"),
        ("/hello", "a=1%002"),
    ),
)
def test_reject_invalid_input_blocks_null_bytes_in_path_or_query(path, query_string):
    mw = security_mod.RejectInvalidInputMiddleware(lambda req: HttpResponse("ok"))
    request = RequestFactory().get("/")
    request.path = path
    request.META["QUERY_STRING"] = query_string

    with pytest.raises(BadRequest, match="Invalid characters in input."):
        mw.process_request(request)


def test_reject_invalid_input_blocks_null_bytes_in_form_post():
    mw = security_mod.RejectInvalidInputMiddleware(lambda req: HttpResponse("ok"))
    request = RequestFactory().post(
        "/submit/",
        data="field=abc%00def",
        content_type="application/x-www-form-urlencoded",
    )

    with pytest.raises(BadRequest, match="Invalid characters in input."):
        mw.process_request(request)


def test_reject_invalid_input_allows_clean_get_and_post():
    mw = security_mod.RejectInvalidInputMiddleware(lambda req: HttpResponse("ok"))
    get_req = RequestFactory().get("/clean/?q=hello")
    post_req = RequestFactory().post(
        "/submit/",
        data={"field": "clean"},
        content_type="application/x-www-form-urlencoded",
    )

    assert mw.process_request(get_req) is None
    assert mw.process_request(post_req) is None


def test_session_validity_middleware_call_branches(monkeypatch):
    downstream = HttpResponse("downstream")
    mw = security_mod.SessionValidityMiddleware(lambda req: downstream)
    request = RequestFactory().get("/orga/")

    gate_resp = HttpResponse("gated", status=401)
    monkeypatch.setattr(mw, "_gate", lambda req: gate_resp)
    assert mw(request) is gate_resp

    monkeypatch.setattr(mw, "_gate", lambda req: None)
    assert mw(request) is downstream


def test_session_validity_middleware_login_url(monkeypatch):
    monkeypatch.setattr(security_mod, "reverse", lambda name: "/orga/login/")
    req_without_event = SimpleNamespace()
    assert (
        security_mod.SessionValidityMiddleware.login_url(req_without_event)
        == "/orga/login/"
    )

    req_with_event = SimpleNamespace(
        event=SimpleNamespace(orga_urls=SimpleNamespace(login="/orga/event/e1/login/"))
    )
    assert (
        security_mod.SessionValidityMiddleware.login_url(req_with_event)
        == "/orga/event/e1/login/"
    )
