# U321 (TeamViewSet.invite) — Bộ test Phân hoạch
import pytest
from django.http import Http404
from rest_framework.exceptions import ValidationError
from pretalx.api.views.team import TeamViewSet
from pretalx.event.models import TeamInvite
from tests.factories import EventFactory, OrganiserFactory, TeamFactory, UserFactory
from tests.utils import make_api_request, make_view


def _invite_view(org, user, team_pk, data):
    req = make_api_request(organiser=org, user=user)
    req._full_data = data
    view = make_view(TeamViewSet, req, pk=team_pk)
    view.action, view.detail = "invite", True
    view.format_kwarg = None
    return req, view


@pytest.mark.django_db
def test_U321_BB_01(mocker):
    org = OrganiserFactory()
    EventFactory(organiser=org)
    admin = UserFactory()
    team = TeamFactory(organiser=org, can_change_teams=True)
    team.members.add(admin)
    mocker.patch("pretalx.event.domain.team.send_team_invite")
    req, view = _invite_view(org, admin, team.pk, {"email": "new@example.com"})
    resp = view.invite(req)
    assert resp.status_code == 201
    assert resp.data["email"] == "new@example.com"
    assert TeamInvite.objects.filter(team=team, email="new@example.com").exists()


@pytest.mark.django_db
def test_U321_BB_02():
    org = OrganiserFactory()
    admin = UserFactory()
    team = TeamFactory(organiser=org, can_change_teams=True)
    team.members.add(admin)
    req, view = _invite_view(org, admin, team.pk, {"email": "not-an-email"})
    with pytest.raises(ValidationError) as exc:
        view.invite(req)
    assert "email" in exc.value.detail
    assert not TeamInvite.objects.filter(team=team).exists()


@pytest.mark.django_db
def test_U321_BB_03():
    org = OrganiserFactory()
    admin = UserFactory()
    member = UserFactory(email="member@example.com")
    team = TeamFactory(organiser=org, can_change_teams=True)
    team.members.add(admin, member)
    req, view = _invite_view(org, admin, team.pk, {"email": "MEMBER@example.com"})
    with pytest.raises(ValidationError, match="This user is already a member of the team."):
        view.invite(req)


@pytest.mark.django_db
def test_U321_BB_04():
    org = OrganiserFactory()
    admin = UserFactory()
    team = TeamFactory(organiser=org, can_change_teams=True)
    team.members.add(admin)
    TeamInvite.objects.create(team=team, email="invited@example.com")
    req, view = _invite_view(org, admin, team.pk, {"email": "invited@example.com"})
    with pytest.raises(ValidationError, match="This user has already been invited to the team."):
        view.invite(req)


@pytest.mark.django_db
def test_U321_BB_05():
    org = OrganiserFactory()
    admin = UserFactory()
    req, view = _invite_view(org, admin, 999999, {"email": "new@example.com"})
    with pytest.raises(Http404):
        view.invite(req)
