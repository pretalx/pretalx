"""V2-066 (User.get_permissions_for_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số nhóm áp dụng cho sự kiện
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Bộ nhớ đệm quyền sự kiện (event_permission_cache), Quyền quản trị viên (is_administrator), Phạm vi sự kiện của nhóm (all_events), Quyền duyệt bài của nhóm (is_reviewer), Giới hạn chủ đề duyệt bài (limit_track_pks)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.person.models.user import User

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def _make_user(*, is_admin=False, teams=None, event_permission_cache=None):
    user = User.__new__(User)
    user.is_administrator = is_admin
    if teams is not None:
        user.__dict__["cached_teams"] = list(teams)
    user.__dict__["event_permission_cache"] = (
        dict(event_permission_cache) if event_permission_cache is not None else {}
    )
    return user


def _make_team(
    *,
    pk,
    organiser_id,
    permission_set=(),
    all_events=False,
    limit_event_pks=(),
    is_reviewer=False,
    limit_track_pks=(),
):
    return SimpleNamespace(
        pk=pk,
        organiser_id=organiser_id,
        permission_set=set(permission_set),
        all_events=all_events,
        limit_event_pks=set(limit_event_pks),
        is_reviewer=is_reviewer,
        limit_track_pks=set(limit_track_pks),
    )


def test_V2_066_BB_01():
    event = SimpleNamespace(pk=1, organiser_id=10)
    user = _make_user(event_permission_cache={event.pk: {"permissions": {"x"}}})
    assert user.get_permissions_for_event(event) == {"x"}


def test_V2_066_BB_02():
    event = SimpleNamespace(pk=1, organiser_id=10)
    other_org_team = _make_team(
        pk=1,
        organiser_id=99,
        permission_set={"is_reviewer"},
        all_events=True,
        is_reviewer=True,
    )
    user = _make_user(is_admin=True, teams=[other_org_team])
    assert user.get_permissions_for_event(event) == {
        "can_create_events",
        "can_change_teams",
        "can_change_organiser_settings",
        "can_change_event_settings",
        "can_change_submissions",
    }
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == set()


def test_V2_066_BB_03():
    event = SimpleNamespace(pk=1, organiser_id=10)
    team = _make_team(
        pk=1,
        organiser_id=10,
        permission_set={"is_reviewer"},
        all_events=True,
        is_reviewer=True,
    )
    user = _make_user(teams=[team])
    assert user.get_permissions_for_event(event) == {"is_reviewer"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {"__all__"}


def test_V2_066_BB_04():
    event = SimpleNamespace(pk=1, organiser_id=10)
    team = _make_team(
        pk=42,
        organiser_id=10,
        permission_set={"is_reviewer"},
        all_events=False,
        limit_event_pks={event.pk},
        is_reviewer=True,
        limit_track_pks={101},
    )
    user = _make_user(teams=[team])
    assert user.get_permissions_for_event(event) == {"is_reviewer"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {team.pk}


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_066_BB_05():
    event = SimpleNamespace(pk=1, organiser_id=10)
    user = _make_user(teams=[])
    assert user.get_permissions_for_event(event) == set()
    assert user.event_permission_cache[event.pk] == {
        "permissions": set(),
        "reviewer_team_pks": set(),
    }


def test_V2_066_BB_06():
    event = SimpleNamespace(pk=1, organiser_id=10)
    team = _make_team(
        pk=1,
        organiser_id=10,
        permission_set={"can_change_submissions"},
        all_events=True,
        is_reviewer=False,
    )
    user = _make_user(teams=[team])
    assert user.get_permissions_for_event(event) == {"can_change_submissions"}
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == set()


def test_V2_066_BB_07():
    event = SimpleNamespace(pk=1, organiser_id=10)
    team_a = _make_team(
        pk=1,
        organiser_id=10,
        permission_set={"is_reviewer"},
        all_events=True,
        is_reviewer=True,
        limit_track_pks=set(),
    )
    team_b = _make_team(
        pk=2,
        organiser_id=10,
        permission_set={"is_reviewer"},
        all_events=True,
        is_reviewer=True,
        limit_track_pks={101},
    )
    user = _make_user(teams=[team_a, team_b])
    user.get_permissions_for_event(event)
    assert user.event_permission_cache[event.pk]["reviewer_team_pks"] == {"__all__"}
