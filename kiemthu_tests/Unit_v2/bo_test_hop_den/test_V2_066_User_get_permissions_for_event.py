"""V2-066 (User.get_permissions_for_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số nhóm áp dụng cho sự kiện
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Bộ nhớ đệm quyền sự kiện (event_permission_cache), Quyền quản trị viên (is_administrator), Phạm vi sự kiện của nhóm (all_events), Quyền duyệt bài của nhóm (is_reviewer), Giới hạn chủ đề duyệt bài (limit_track_pks)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.person.models.user import validate_username
from tests.factories import EventFactory, OrganiserFactory, TeamFactory, TrackFactory, UserFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
def test_U080_BB_05():
    event = EventFactory()
    user = UserFactory()
    assert user.get_permissions_for_event(event) == set()
    assert user.event_permission_cache[event.pk] == {
        "permissions": set(),
        "reviewer_team_pks": set(),
    }

@pytest.mark.django_db
def test_U080_BB_06():
    event = EventFactory()
    user = UserFactory()
    _team(user, event.organiser, all_events=True, can_change_submissions=True)
    assert user.get_permissions_for_event(event) == {"can_change_submissions"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == set()

@pytest.mark.django_db
def test_U080_BB_07():
    event = EventFactory()
    user = UserFactory()
    track = TrackFactory(event=event)
    _team(user, event.organiser, all_events=True, is_reviewer=True)
    _team(user, event.organiser, all_events=True, is_reviewer=True, limit_tracks=[track])
    user.get_permissions_for_event(event)
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {"__all__"}
