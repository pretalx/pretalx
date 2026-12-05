"""V2-346 (OrganiserDetail.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_administrator, request.organiser
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
