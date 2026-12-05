# U118 (RejectInvalidInputMiddleware.process_request) — Bộ test Cận biên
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


def test_U118_BB_10():
    mw = RejectInvalidInputMiddleware(lambda r: HttpResponse())
    for qs in ("q=%0", "q=%01"):
        req = _rf.get("/")
        req.META["QUERY_STRING"] = qs
        assert mw.process_request(req) is None
