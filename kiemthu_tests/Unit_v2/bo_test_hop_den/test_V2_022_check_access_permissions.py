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
