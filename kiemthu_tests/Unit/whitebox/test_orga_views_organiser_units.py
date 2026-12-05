from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import RequestFactory

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import OrganiserDetail, TeamMemberDelete

pytestmark = pytest.mark.unit


def _make_team_member_delete(monkeypatch, warnings=None, error=None):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    recorded = {"success": [], "warning": [], "error": [], "removed": []}
    monkeypatch.setattr(
        organiser_views.messages,
        "success",
        lambda req, msg: recorded["success"].append(str(msg)),
    )
    monkeypatch.setattr(
        organiser_views.messages,
        "warning",
        lambda req, msg: recorded["warning"].append(str(msg)),
    )
    monkeypatch.setattr(
        organiser_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )

    def fake_remove(*, team, member, actor):
        if error is not None:
            raise error
        recorded["removed"].append((team, member, actor))

    monkeypatch.setattr(organiser_views, "remove_team_member", fake_remove)
    monkeypatch.setattr(
        organiser_views,
        "check_access_permissions",
        lambda org: warnings or [],
    )

    view = TeamMemberDelete()
    view.team = SimpleNamespace(orga_urls=SimpleNamespace(base="/orga/teams/1/"))
    view.member = SimpleNamespace(pk=2)
    view.request = RequestFactory().post("/orga/teams/1/delete/2/")
    view.request.user = SimpleNamespace(pk=1)
    view.request.organiser = SimpleNamespace(pk=10)
    return view, recorded


def test_team_member_delete_post_success_with_warnings(monkeypatch):
    view, recorded = _make_team_member_delete(
        monkeypatch, warnings=[("perm", "Warning 1"), ("perm2", "Warning 2")]
    )

    response = view.post(view.request)

    assert response.status_code == 302
    assert response.url == "/orga/teams/1/"
    assert len(recorded["removed"]) == 1
    assert len(recorded["success"]) == 1
    assert recorded["warning"] == ["Warning 1", "Warning 2"]
    assert recorded["error"] == []


def test_team_member_delete_post_success_without_warnings(monkeypatch):
    view, recorded = _make_team_member_delete(monkeypatch, warnings=[])

    response = view.post(view.request)

    assert response.status_code == 302
    assert recorded["warning"] == []
    assert len(recorded["success"]) == 1


@pytest.mark.parametrize(
    "exc",
    (ValidationError("cannot remove"), IntegrityError("db constraint")),
)
def test_team_member_delete_post_handles_errors(monkeypatch, exc):
    view, recorded = _make_team_member_delete(monkeypatch, error=exc)

    response = view.post(view.request)

    assert response.status_code == 302
    assert response.url == "/orga/teams/1/"
    assert len(recorded["error"]) == 1
    assert recorded["warning"] == []


def test_organiser_detail_get_context_data_admin_with_organiser(monkeypatch):
    monkeypatch.setattr(
        organiser_views.CreateOrUpdateView,
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(
        organiser_views, "delete_link", lambda url: f"delete:{url}"
    )
    monkeypatch.setattr(organiser_views, "Button", lambda: "save-btn")

    view = OrganiserDetail()
    view.request = SimpleNamespace(
        user=SimpleNamespace(is_administrator=True, has_perm=lambda *a: True),
        organiser=SimpleNamespace(orga_urls=SimpleNamespace(delete="/orga/org/delete/")),
    )

    ctx = view.get_context_data()

    assert ctx["submit_buttons_extra"] == ["delete:/orga/org/delete/"]
    assert ctx["submit_buttons"] == ["save-btn"]


@pytest.mark.parametrize(
    ("is_admin", "has_organiser"),
    ((False, True), (True, False)),
)
def test_organiser_detail_get_context_data_without_delete_button(
    monkeypatch, is_admin, has_organiser
):
    monkeypatch.setattr(
        organiser_views.CreateOrUpdateView,
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(organiser_views, "Button", lambda: "save-btn")

    view = OrganiserDetail()
    request = SimpleNamespace(
        user=SimpleNamespace(is_administrator=is_admin, has_perm=lambda *a: True)
    )
    if has_organiser:
        request.organiser = SimpleNamespace(
            orga_urls=SimpleNamespace(delete="/orga/org/delete/")
        )
    view.request = request

    ctx = view.get_context_data()

    assert "submit_buttons_extra" not in ctx
    assert ctx["submit_buttons"] == ["save-btn"]
