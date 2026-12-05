# U118 (RejectInvalidInputMiddleware.process_request) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('query_string', ['q=%00'], ids=['U118-BB-09'])
def test_reject_invalid_query_string(query_string):
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    req = _rf.get("/democon/")
    req.META["QUERY_STRING"] = query_string
    with pytest.raises(BadRequest, match="Invalid characters in input."):
        mw.process_request(req)


def test_U118_BB_10():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    for qs in ("q=%0", "q=%01"):
        req = _rf.get("/")
        req.META["QUERY_STRING"] = qs
        assert mw.process_request(req) is None
