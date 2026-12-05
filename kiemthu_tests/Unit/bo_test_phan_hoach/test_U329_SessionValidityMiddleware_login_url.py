# U329 (SessionValidityMiddleware.login_url) — Bộ test Phân hoạch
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
