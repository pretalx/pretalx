"""V2-345 (TeamMemberDelete.post) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: số warnings (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U290 (TeamMemberDelete.post) — Bộ test Biên & Cận biên


import pytest


from django.contrib import messages


from django.contrib.messages import get_messages


from django.db import IntegrityError


from django.urls import reverse


from pretalx.common.models.log import ActivityLog


from pretalx.common.ui import Button, LinkButton


from tests.factories import EventFactory, OrganiserFactory, TeamFactory, UserFactory


from tests.utils import make_orga_user


from tests.factories import EventFactory, TeamFactory, UserFactory


@pytest.fixture
def event():
    return EventFactory(name="Demo")


@pytest.fixture
def orga_user(event):
    return make_orga_user(event)


@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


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
@pytest.mark.parametrize('warnings', [[('code', 'w1')], [('c1', 'w1'), ('c2', 'w2')]], ids=['U290-BB-05', 'U290-BB-06'])
def test_team_member_delete_warnings(team_ctx, mocker, warnings):
    client, team, member, url = team_ctx
    mocker.patch("pretalx.orga.views.organiser.check_access_permissions", return_value=warnings)
    response = client.post(url)
    assert _msgs(response, messages.WARNING) == [w for __, w in warnings]
    assert _msgs(response, messages.SUCCESS) == [REMOVED]
    assert response.url == team.orga_urls.base
