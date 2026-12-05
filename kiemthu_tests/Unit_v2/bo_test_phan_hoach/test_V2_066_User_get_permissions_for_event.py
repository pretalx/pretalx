"""V2-066 (User.get_permissions_for_event) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: team liên quan, event_permission_cache[event.pk], is_administrator, team.is_reviewer & limit_track_pks (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U080 (User.get_permissions_for_event) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.person.models.user import validate_username
from tests.factories import EventFactory, OrganiserFactory, TeamFactory, TrackFactory, UserFactory


MARKUP_MSG = "Your username must not contain HTML or other markup."

def _team(user, organiser, **kwargs):
    events = kwargs.pop("limit_events", None)
    tracks = kwargs.pop("limit_tracks", None)
    kwargs.setdefault("can_change_submissions", False)
    team = TeamFactory(organiser=organiser, **kwargs)
    team.members.add(user)
    if events:
        team.limit_events.add(*events)
    if tracks:
        team.limit_tracks.add(*tracks)
    return team


@pytest.mark.django_db
def test_U080_BB_01(django_assert_num_queries):
    event = EventFactory()
    user = UserFactory()
    user.event_permission_cache = {event.pk: {"permissions": {"x"}}}
    with django_assert_num_queries(0):
        assert user.get_permissions_for_event(event) == {"x"}


@pytest.mark.django_db
def test_U080_BB_02():
    event = EventFactory()
    user = UserFactory(is_administrator=True)
    _team(user, OrganiserFactory(), all_events=True, is_reviewer=True)
    assert user.get_permissions_for_event(event) == {
        "can_create_events",
        "can_change_teams",
        "can_change_organiser_settings",
        "can_change_event_settings",
        "can_change_submissions",
    }
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == set()


@pytest.mark.django_db
def test_U080_BB_03():
    event = EventFactory()
    user = UserFactory()
    _team(user, event.organiser, all_events=True, is_reviewer=True)
    assert user.get_permissions_for_event(event) == {"is_reviewer"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {"__all__"}


@pytest.mark.django_db
def test_U080_BB_04():
    event = EventFactory()
    user = UserFactory()
    t1 = TrackFactory(event=event)
    team = _team(user, event.organiser, limit_events=[event], is_reviewer=True, limit_tracks=[t1])
    assert user.get_permissions_for_event(event) == {"is_reviewer"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {team.pk}
