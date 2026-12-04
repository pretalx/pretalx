import pytest
from django.contrib import messages
from django.contrib.messages import get_messages
from django.db import IntegrityError
from django.urls import reverse

from pretalx.common.models.log import ActivityLog
from pretalx.common.ui import Button, LinkButton
from tests.factories import EventFactory, OrganiserFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user

REMOVED = "The member was removed from the team."
FULL_PERMS = dict(
    can_change_teams=True,
    can_create_events=True,
    can_change_organiser_settings=True,
    can_change_event_settings=True,
    all_events=True,
)


def _msgs(response, level):
    return [str(m) for m in get_messages(response.wsgi_request) if m.level == level]


@pytest.fixture
def team_ctx(client):
    event = EventFactory()
    team = TeamFactory(organiser=event.organiser, **FULL_PERMS)
    member, actor = UserFactory(), UserFactory()
    team.members.add(member, actor)
    other = TeamFactory(organiser=event.organiser, **FULL_PERMS)
    other.members.add(UserFactory())
    client.force_login(actor)
    url = reverse(
        "orga:organiser.teams.members.delete",
        kwargs={"organiser": event.organiser.slug, "team_pk": team.pk, "user_pk": member.pk},
    )
    return client, team, member, url


@pytest.mark.django_db
def test_U290_BB_01(team_ctx):
    client, team, member, url = team_ctx
    response = client.post(url)
    assert not team.members.filter(pk=member.pk).exists()
    assert ActivityLog.objects.filter(action_type="pretalx.team.remove_member", object_id=team.pk).exists()
    assert _msgs(response, messages.SUCCESS) == [REMOVED]
    assert _msgs(response, messages.WARNING) == []
    assert response.status_code == 302
    assert response.url == team.orga_urls.base


@pytest.mark.django_db
@pytest.mark.parametrize(
    "warnings",
    [
        [("c1", "w1"), ("c2", "w2"), ("c3", "w3")],
        [("code", "w1")],
        [("c1", "w1"), ("c2", "w2")],
    ],
    ids=["U290-BB-02", "U290-BB-05", "U290-BB-06"],
)
def test_team_member_delete_warnings(team_ctx, mocker, warnings):
    client, team, member, url = team_ctx
    mocker.patch("pretalx.orga.views.organiser.check_access_permissions", return_value=warnings)
    response = client.post(url)
    assert _msgs(response, messages.WARNING) == [w for __, w in warnings]
    assert _msgs(response, messages.SUCCESS) == [REMOVED]
    assert response.url == team.orga_urls.base


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list",
    strict=True,
)
def test_U290_BB_03(client):
    organiser = OrganiserFactory()
    team = TeamFactory(organiser=organiser, **FULL_PERMS)
    member = UserFactory()
    team.members.add(member)
    client.force_login(member)
    url = reverse(
        "orga:organiser.teams.members.delete",
        kwargs={"organiser": organiser.slug, "team_pk": team.pk, "user_pk": member.pk},
    )
    response = client.post(url)
    assert team.members.filter(pk=member.pk).exists()
    errors = _msgs(response, messages.ERROR)
    assert len(errors) == 1
    assert errors[0].startswith("There must be at least one team with the permission to change teams")
    assert _msgs(response, messages.SUCCESS) == []
    assert response.url == team.orga_urls.base


@pytest.mark.django_db
def test_U290_BB_04(team_ctx, mocker):
    client, team, member, url = team_ctx
    mocker.patch("pretalx.orga.views.organiser.remove_team_member", side_effect=IntegrityError("dup"))
    response = client.post(url)
    assert _msgs(response, messages.ERROR) == ["dup"]
    assert _msgs(response, messages.WARNING) == []
    assert response.url == team.orga_urls.base


@pytest.mark.django_db
def test_U291_BB_01(client):
    organiser = OrganiserFactory()
    client.force_login(UserFactory(is_administrator=True))
    response = client.get(organiser.orga_urls.settings)
    extra = response.context["submit_buttons_extra"]
    assert len(extra) == 1 and isinstance(extra[0], LinkButton)
    assert extra[0].href == organiser.orga_urls.delete
    buttons = response.context["submit_buttons"]
    assert len(buttons) == 1 and isinstance(buttons[0], Button)


@pytest.mark.django_db
def test_U291_BB_02(client):
    event = EventFactory()
    user = make_orga_user(event, can_change_organiser_settings=True)
    client.force_login(user)
    response = client.get(event.organiser.orga_urls.settings)
    assert "submit_buttons_extra" not in response.context
    assert len(response.context["submit_buttons"]) == 1


@pytest.mark.django_db
def test_U291_BB_03(client):
    client.force_login(UserFactory(is_administrator=True))
    response = client.get(reverse("orga:organiser.create"))
    assert response.status_code == 200
    assert "submit_buttons_extra" not in response.context
    assert len(response.context["submit_buttons"]) == 1
