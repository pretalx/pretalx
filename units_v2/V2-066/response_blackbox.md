# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-066` (`User.get_permissions_for_event`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_066_User_get_permissions_for_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số nhóm áp dụng cho sự kiện | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bộ nhớ đệm quyền sự kiện (`event_permission_cache`), Quyền quản trị viên (`is_administrator`), Phạm vi sự kiện của nhóm (`all_events`), Quyền duyệt bài của nhóm (`is_reviewer`), Giới hạn chủ đề duyệt bài (`limit_track_pks`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ nhớ đệm quyền sự kiện (event_permission_cache) | P1: đã có khóa 'permissions' → trả từ cache; P2: chưa có khóa 'permissions' | — |
| Quyền quản trị viên (is_administrator) | P1: True (thêm 5 quyền quản trị); P2: False | — |
| Số nhóm áp dụng cho sự kiện | P1: 0 nhóm (rỗng); P2: từ 1 nhóm trở lên | — |
| Phạm vi sự kiện của nhóm (all_events) | P1: cùng tổ chức và áp dụng mọi sự kiện; P2: cùng tổ chức và chứa sự kiện trong limit_event_pks; P3: khác tổ chức hoặc không chứa sự kiện (bị loại) | — |
| Quyền duyệt bài của nhóm (is_reviewer) | P1: True (nhóm duyệt bài); P2: False (không phải nhóm duyệt bài) | — |
| Giới hạn chủ đề duyệt bài (limit_track_pks) | P1: rỗng (duyệt mọi chủ đề → '__all__'); P2: có ít nhất 1 chủ đề giới hạn | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-066-BB-01` | Phân hoạch | event_permission_cache: P1 | event_permission_cache {E.pk: {'permissions': {'x'}}} | get_permissions_for_event(E) | Trả {'x'} không truy vấn team | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-02` | Phân hoạch | event_permission_cache: P2; is_administrator: P1; Phạm vi sự kiện của nhóm: P3 | user là administrator; thuộc team của organiser khác với permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả đúng {'can_create_events','can_change_teams','can_change_organiser_settings','can_change_event_settings','can_change_submissions'} (không có 'is_reviewer'); cache reviewer_team_pks == set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-03` | Phân hoạch | event_permission_cache: P2; is_administrator: P2; Phạm vi sự kiện: P1; is_reviewer: P1; limit_track_pks: P1 | team cùng organiser all_events, is_reviewer=True, limit_track_pks rỗng | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {'__all__'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-04` | Phân hoạch | event_permission_cache: P2; is_administrator: P2; Phạm vi sự kiện: P2; is_reviewer: P1; limit_track_pks: P2 | team cùng organiser, limit_events=[E], is_reviewer=True, limit_track_pks=[t1] | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {team.pk} | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-05` | Biên | Số nhóm áp dụng cho sự kiện = 0 | user không admin, không team | get_permissions_for_event(E) | Trả set(); cache[E.pk]=={'permissions': set(), 'reviewer_team_pks': set()} | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-06` | Cận biên | Số nhóm áp dụng cho sự kiện = 1; is_reviewer: P2 | 1 team all_events không reviewer, permission_set {'can_change_submissions'} | get_permissions_for_event(E) | Trả {'can_change_submissions'}; reviewer_team_pks == set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-07` | Cận biên | Số nhóm áp dụng cho sự kiện = 2; limit_track_pks: P1 và P2 | 2 team: A reviewer không giới hạn track, B reviewer giới hạn track | get_permissions_for_event(E) | reviewer_team_pks == {'__all__'} (bỏ qua team B) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_066_User_get_permissions_for_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_066_User_get_permissions_for_event.py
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
```
