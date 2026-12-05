# U139 (CRUDView.get_url_pattern) — Bộ test Hộp trắng (C2)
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


from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.views import generic
from pretalx.common.views.generic import (
    CRUDView,
    CreateOrUpdateView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit

def _make_form(*, instance=None, changed=True):
    saved = []

    def save():
        saved.append(instance)

    return SimpleNamespace(
        instance=instance,
        save=save,
        has_changed=lambda: changed,
        saved=saved,
    )


@pytest.mark.parametrize(
    ("detail_is_update", "action", "expected"),
    (
        (False, "list", "items/"),
        (False, "create", "items/new/"),
        (False, "detail", "items/<int:pk>/"),
        (True, "update", "items/<int:pk>/"),
        (False, "update", "items/<int:pk>/edit/"),
        (False, "delete", "items/<int:pk>/delete/"),
        (False, "unknown", None),
    ),
)
def test_crud_view_get_url_pattern(detail_is_update, action, expected):
    class CustomCRUD(CRUDView):
        path_converter = "int"
        lookup_field = "pk"

    CustomCRUD.detail_is_update = detail_is_update

    assert CustomCRUD.get_url_pattern("items", action) == expected
