# U321 (TeamViewSet.invite) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import exceptions
from pretalx.api.views import team as team_views


pytestmark = pytest.mark.unit

def _make_view_and_request(monkeypatch):
    team = SimpleNamespace(pk=1)
    view = team_views.TeamViewSet()
    monkeypatch.setattr(view, "get_object", lambda: team)
    monkeypatch.setattr(view, "get_serializer_context", lambda: {"ctx": True})
    monkeypatch.setattr(
        team_views,
        "TeamInviteCreateSerializer",
        lambda data=None: SimpleNamespace(
            is_valid=lambda raise_exception=False: True,
            validated_data={"email": data["email"]},
        ),
    )
    request = SimpleNamespace(data={"email": "user@example.com"})
    return view, team, request


def test_team_invite_translates_django_validation_error(monkeypatch):
    view, _, request = _make_view_and_request(monkeypatch)

    def fake_create_team_invite(*, team, email):
        raise DjangoValidationError("Already invited")

    monkeypatch.setattr(team_views, "create_team_invite", fake_create_team_invite)

    with pytest.raises(exceptions.ValidationError) as exc_info:
        view.invite(request)

    assert exc_info.value.detail == ["Already invited"]
