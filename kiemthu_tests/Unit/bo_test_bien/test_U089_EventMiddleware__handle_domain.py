# U089 (EventMiddleware._handle_domain) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.core.exceptions import DisallowedHost


from django.http import Http404, HttpResponse


from django.test import RequestFactory, override_settings


from django.urls import Resolver404, ResolverMatch, resolve


from django.utils import timezone, translation


from django_scopes import get_scope


from pretalx.common.middleware.event import EventMiddleware


from tests.factories import EventFactory, UserFactory


from tests.utils import make_orga_user, make_request


_rf = RequestFactory()


def _setup_host(request, host):
    from django.http.request import split_domain_port

    request.host, request.port = split_domain_port(host)
    request.uses_custom_domain = False
    return request


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_10():
    req = _setup_host(make_request(None, path="/"), "pretalx.example.com")
    resp = EventMiddleware(lambda r: HttpResponse())._handle_domain(
        req, resolve("/"), "pretalx.example.com"
    )
    assert req.uses_custom_domain is False
    assert resp is None


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_11():
    req = _setup_host(make_request(None, path="/"), "pretalx.example.com:8443")
    with pytest.raises(DisallowedHost, match="Unknown host: pretalx.example.com:8443"):
        EventMiddleware(lambda r: HttpResponse())._handle_domain(
            req, resolve("/"), "pretalx.example.com:8443"
        )
    assert req.uses_custom_domain is True
