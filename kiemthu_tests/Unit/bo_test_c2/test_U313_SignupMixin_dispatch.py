# U313 (SignupMixin.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.agenda.views import talk as talk_views


pytestmark = pytest.mark.unit

def _make_signup_view(event, public_url="/event/talk/ABC/"):
    view = talk_views.SignupMixin()
    view.submission = SimpleNamespace(urls=SimpleNamespace(public=public_url))
    return view


def test_signup_mixin_dispatch_redirects_anonymous_user(monkeypatch):
    calls = []
    event = SimpleNamespace(slug="test-event")
    request = RequestFactory().get("/event/talk/ABC/signup/")
    request.event = event
    request.user = SimpleNamespace(is_authenticated=False)
    view = _make_signup_view(event)

    def fake_build_login_redirect_url(req_event, next_url, fragment=None):
        calls.append((req_event, next_url, fragment))
        return "/login/?next=/event/talk/ABC/#signup"

    monkeypatch.setattr(
        talk_views, "build_login_redirect_url", fake_build_login_redirect_url
    )

    response = view.dispatch(request)

    assert response.status_code == 302
    assert response["Location"] == "/login/?next=/event/talk/ABC/#signup"
    assert calls == [(event, "/event/talk/ABC/", "signup")]


def test_signup_mixin_dispatch_delegates_for_authenticated_user(monkeypatch):
    calls = []
    event = SimpleNamespace(slug="test-event")
    request = RequestFactory().get("/event/talk/ABC/signup/")
    request.event = event
    request.user = SimpleNamespace(is_authenticated=True)
    view = _make_signup_view(event)

    def fake_super_dispatch(self, req, *args, **kwargs):
        calls.append((req, args, kwargs))
        return "dispatched"

    monkeypatch.setattr(
        talk_views.TalkMixin, "dispatch", fake_super_dispatch, raising=False
    )

    result = view.dispatch(request, "pos", slug="ABC")

    assert result == "dispatched"
    assert calls == [(request, ("pos",), {"slug": "ABC"})]
