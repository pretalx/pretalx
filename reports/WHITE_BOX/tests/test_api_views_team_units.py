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


def test_team_invite_creates_and_serializes_invite(monkeypatch):
    view, team, request = _make_view_and_request(monkeypatch)
    invite = SimpleNamespace(pk=10)
    create_calls = []

    def fake_create_team_invite(*, team, email):
        create_calls.append((team, email))
        return invite

    monkeypatch.setattr(team_views, "create_team_invite", fake_create_team_invite)
    monkeypatch.setattr(
        team_views,
        "TeamInviteSerializer",
        lambda obj, context=None: SimpleNamespace(
            data={"id": obj.pk, "context": context}
        ),
    )

    response = view.invite(request)

    assert response.status_code == 201
    assert response.data == {"id": 10, "context": {"ctx": True}}
    assert create_calls == [(team, "user@example.com")]


def test_team_invite_translates_django_validation_error(monkeypatch):
    view, _, request = _make_view_and_request(monkeypatch)

    def fake_create_team_invite(*, team, email):
        raise DjangoValidationError("Already invited")

    monkeypatch.setattr(team_views, "create_team_invite", fake_create_team_invite)

    with pytest.raises(exceptions.ValidationError) as exc_info:
        view.invite(request)

    assert exc_info.value.detail == ["Already invited"]
