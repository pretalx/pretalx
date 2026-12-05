# U118 (RejectInvalidInputMiddleware.process_request) — Bộ test Hộp trắng (C2)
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
