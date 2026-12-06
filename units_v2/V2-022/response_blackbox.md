# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-022` (`check_access_permissions`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/validators/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_022_check_access_permissions.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số thành viên trong nhóm (member_count) | Số lượng phần tử (bước nhảy 1) | 2 thành viên | 0, 1 thành viên (không thể < 0; >0 mới được tính) |
| Số nhóm có quyền đổi nhóm (can_change_teams) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 nhóm (không thể < 0; 0 báo lỗi) |
| Số nhóm có quyền tạo sự kiện (can_create_events) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 nhóm (không thể < 0; 0 cảnh báo) |
| Số nhóm có quyền sửa cài đặt đơn vị (can_change_organiser_settings) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 nhóm (không thể < 0; 0 cảnh báo) |
| Số sự kiện của đơn vị (organiser.events) | Số lượng phần tử (bước nhảy 1) | 2 sự kiện | 0, 1, 2 sự kiện (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Nhóm bị loại trừ (exclude_team), Quyền truy cập sự kiện của nhóm.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số thành viên trong nhóm (member_count) | P1: có từ 1 thành viên trở lên; P2: nhóm 0 thành viên (bị bỏ qua) | — |
| Nhóm bị loại trừ (exclude_team) | P1: không loại trừ (None); P2: chỉ định một nhóm của đơn vị | — |
| Số nhóm có quyền đổi nhóm (can_change_teams) | P1: có từ 1 nhóm trở lên | P2: 0 nhóm → ValidationError |
| Số nhóm có quyền tạo sự kiện (can_create_events) | P1: có từ 1 nhóm trở lên; P2: 0 nhóm → cảnh báo no_can_create_events | — |
| Số nhóm có quyền sửa cài đặt đơn vị (can_change_organiser_settings) | P1: có từ 1 nhóm trở lên; P2: 0 nhóm → cảnh báo no_can_change_organiser_settings | — |
| Số sự kiện của đơn vị (organiser.events) | P1: 0 sự kiện; P2: có từ 1 sự kiện trở lên | — |
| Quyền truy cập sự kiện của nhóm | P1: mọi sự kiện có nhóm truy cập và có quyền sửa cài đặt; P2: sự kiện có nhóm truy cập nhưng không có quyền sửa cài đặt → cảnh báo | P3: sự kiện không có nhóm nào truy cập → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-022-BB-01` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P2 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); 1 event E | organiser, exclude_team=None | Trả về [] (không warning, không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-02` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P2; team can_change_teams: P1; team can_create_events: P2; team can_change_organiser_settings: P2; organiser.events / quyền theo event: P1 | organiser không có event; T(member=1, all_events=True, can_change_teams=True, can_create_events=False, can_change_organiser_settings=False); T2(member=1, đủ mọi quyền) | organiser, exclude_team=T2 | [('no_can_create_events','Nobody on your teams has the permission to create new events.'), ('no_can_change_organiser_settings','Nobody on your teams has the permission to change organiser-level settings.')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-03` | Phân hoạch | teams có member (member_count>0): P2; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P3 | T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=False); T0(member=0, all_events=True, đủ mọi quyền kể cả can_change_event_settings); event E name='Conf' | organiser, exclude_team=None | [('no_can_change_event_settings','Nobody on your teams has the permissions to change settings for the event Conf')] (T0 bị bỏ qua vì 0 member) | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-04` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P2 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True, all_events=True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-05` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P4 | T(member=1, all_events=False, limit_events=[], đủ quyền khác); event E name='Conf' | organiser | ValidationError 'There must be at least one team with access to every event. Currently, nobody has access to Conf.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-06` | Biên | events: 0 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); không event | organiser | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-07` | Biên | can_change_teams: 0 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-08` | Biên | member_count: 0 | team T có đủ quyền nhưng 0 member | organiser | ValidationError (can_change_teams) vì T bị loại | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-09` | Cận biên | events: 2, event thứ 2 không ai truy cập | T(all_events=False, limit_events=[E1]); E1, E2 | organiser | ValidationError nhắc tên E2 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_022_check_access_permissions.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_022_check_access_permissions.py
"""V2-022 (check_access_permissions) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Input [organiser, exclude_team] → teams có member (member_count>0), team can_change_teams, team can_create_events, team can_change_organiser_settings, organiser.events / quyền theo event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): exclude_team
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.organiser import check_access_permissions

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

FULL = dict(
    all_events=True,
    can_change_teams=True,
    can_create_events=True,
    can_change_organiser_settings=True,
    can_change_event_settings=True,
)

MSG_TEAMS = "There must be at least one team with the permission to change teams"


class _Rel:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return list(self._items)

    def add(self, item):
        self._items.append(item)


class _TeamQuery:
    def __init__(self, teams):
        self._teams = list(teams)

    def all(self):
        return _TeamQuery(self._teams)

    def annotate(self, **kwargs):
        return self

    def filter(self, **kwargs):
        teams = self._teams
        if "member_count__gt" in kwargs:
            gt = kwargs["member_count__gt"]
            teams = [t for t in teams if t.member_count > gt]
        return _TeamQuery(teams)

    def prefetch_related(self, *args):
        return self

    def exclude(self, pk=None):
        return _TeamQuery([t for t in self._teams if t.pk != pk])

    def __iter__(self):
        return iter(self._teams)


@pytest.fixture
def organiser():
    org = SimpleNamespace(pk=1, _teams=[], _events=[])
    org.teams = _TeamQuery(org._teams)
    org.events = _Rel(org._events)
    return org


def _event(organiser, name="Conf"):
    ev = SimpleNamespace(pk=len(organiser._events) + 1, name=name, organiser=organiser)
    organiser._events.append(ev)
    organiser.events = _Rel(organiser._events)
    return ev


def _team(organiser, members=1, limit_events=(), **flags):
    team = SimpleNamespace(
        pk=len(organiser._teams) + 1,
        member_count=members,
        limit_events=_Rel(limit_events),
        **{**FULL, **flags},
    )
    organiser._teams.append(team)
    organiser.teams = _TeamQuery(organiser._teams)
    return team


def test_V2_022_BB_01(organiser):
    _team(organiser)
    _event(organiser)
    assert check_access_permissions(organiser, exclude_team=None) == []


def test_V2_022_BB_02(organiser):
    _team(organiser, can_create_events=False, can_change_organiser_settings=False)
    t2 = _team(organiser)
    result = check_access_permissions(organiser, exclude_team=t2)
    assert [(code, str(msg)) for code, msg in result] == [
        ("no_can_create_events", "Nobody on your teams has the permission to create new events."),
        (
            "no_can_change_organiser_settings",
            "Nobody on your teams has the permission to change organiser-level settings.",
        ),
    ]


def test_V2_022_BB_03(organiser):
    _team(organiser, can_change_event_settings=False)
    _team(organiser, members=0)
    _event(organiser, name="Conf")
    result = check_access_permissions(organiser, exclude_team=None)
    assert [(code, str(msg)) for code, msg in result] == [
        (
            "no_can_change_event_settings",
            "Nobody on your teams has the permissions to change settings for the event Conf",
        ),
    ]


def test_V2_022_BB_05(organiser):
    _team(organiser, all_events=False)
    _event(organiser, name="Conf")
    with pytest.raises(ValidationError) as exc:
        check_access_permissions(organiser)
    assert exc.value.messages == [
        "There must be at least one team with access to every event. "
        "Currently, nobody has access to Conf."
    ]


@pytest.mark.parametrize("members, flags", [(1, {"can_change_teams": False})], ids=["V2-022-BB-04"])
def test_no_team_can_change_teams(organiser, members, flags):
    _team(organiser, members=members, **flags)
    _event(organiser)
    with pytest.raises(ValidationError, match=MSG_TEAMS):
        check_access_permissions(organiser)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_022_BB_06(organiser):
    _team(organiser)
    assert check_access_permissions(organiser) == []


@pytest.mark.parametrize(
    "members, flags",
    [(1, {"can_change_teams": False}), (0, {})],
    ids=["V2-022-BB-07", "V2-022-BB-08"],
)
def test_no_team_can_change_teams_bva(organiser, members, flags):
    _team(organiser, members=members, **flags)
    _event(organiser)
    with pytest.raises(ValidationError, match=MSG_TEAMS):
        check_access_permissions(organiser)


def test_V2_022_BB_09(organiser):
    e1 = _event(organiser, name="E1")
    _event(organiser, name="E2")
    _team(organiser, all_events=False, limit_events=[e1])
    with pytest.raises(ValidationError) as exc:
        check_access_permissions(organiser)
    assert "E2" in exc.value.messages[0]
```
