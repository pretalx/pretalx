"""V2-021 (post_create_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): display_settings
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): deadline, event.logo, user.teams (quyền điều khiển)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock
from zoneinfo import ZoneInfo

import pytest
from django.db import transaction

from pretalx.event.domain import event as domain


class _DummyM2M:
    def __init__(self):
        self._items = []

    def add(self, *items):
        self._items.extend(items)

    def all(self):
        return list(self._items)


class _DummyTeamQuery:
    def __init__(self, teams=None):
        self._teams = list(teams or [])

    def filter(self, **kwargs):
        matched = [
            t
            for t in self._teams
            if all(getattr(t, k, None) == v for k, v in kwargs.items())
        ]
        return _DummyTeamQuery(matched)

    def exists(self):
        return bool(self._teams)

    def count(self):
        return len(self._teams)

    def get(self, **kwargs):
        for t in self._teams:
            if all(getattr(t, k, None) == v for k, v in kwargs.items()):
                return t
        raise LookupError(f"Team not found for {kwargs}")

    def create(self, **kwargs):
        team = SimpleNamespace(
            **kwargs,
            members=_DummyM2M(),
            limit_events=_DummyM2M(),
        )
        self._teams.append(team)
        return team


@pytest.fixture(autouse=True)
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: False)


@pytest.fixture
def organiser():
    return SimpleNamespace(pk=1, teams=_DummyTeamQuery())


@pytest.fixture
def event(organiser):
    return SimpleNamespace(
        pk=10,
        name="Conf",
        organiser=organiser,
        timezone="UTC",
        tz=dt.UTC,
        cfp=SimpleNamespace(deadline=None, save=MagicMock()),
        display_settings={},
        logo=None,
        save=MagicMock(),
        process_image=MagicMock(),
    )


@pytest.fixture
def user():
    return SimpleNamespace(pk=100, teams=_DummyTeamQuery())


def _control_team(user, organiser, **flags):
    defaults = dict(
        organiser=organiser,
        all_events=True,
        can_change_event_settings=True,
        can_change_submissions=True,
    )
    team = SimpleNamespace(**{**defaults, **flags}, members=_DummyM2M(), limit_events=_DummyM2M())
    team.members.add(user)
    organiser.teams._teams.append(team)
    user.teams._teams.append(team)
    return team


def _spy_event(mocker, event):
    save = mocker.patch.object(event, "save")
    img = mocker.patch.object(event, "process_image")
    return save, img


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def test_V2_021_BB_01(event, user, mocker):
    _control_team(user, event.organiser)
    deadline = event.cfp.deadline
    teams = event.organiser.teams.count()
    save, img = _spy_event(mocker, event)
    domain.post_create_event(event, user=user, deadline=None, display_settings=None)
    assert event.cfp.deadline == deadline
    event.cfp.save.assert_not_called()
    save.assert_not_called()
    img.assert_not_called()
    assert event.organiser.teams.count() == teams


def test_V2_021_BB_02(event, user, mocker):
    event.timezone = "Europe/Berlin"
    event.tz = ZoneInfo("Europe/Berlin")
    event.logo = "logo.png"
    event.display_settings = {"header_pattern": ""}
    _control_team(user, event.organiser, can_change_submissions=False)
    save, img = _spy_event(mocker, event)
    domain.post_create_event(
        event,
        user=user,
        deadline=dt.datetime(2027, 1, 1, 12, 0),
        display_settings={"header_pattern": "topo", "imprint_url": ""},
    )
    assert event.cfp.deadline == dt.datetime(2027, 1, 1, 12, 0, tzinfo=event.tz)
    event.cfp.save.assert_called_once_with()
    assert event.display_settings == {"header_pattern": "topo"}
    save.assert_called_once_with(update_fields=["display_settings"])
    img.assert_called_once_with("logo")
    team = event.organiser.teams.get(name=f"Team {event.name}")
    assert team.can_change_event_settings and team.can_change_submissions
    assert user in team.members.all()
    assert event in team.limit_events.all()


def test_V2_021_BB_03(event, user, mocker):
    other_organiser = SimpleNamespace(pk=2, teams=_DummyTeamQuery())
    _control_team(user, other_organiser)
    before = dict(event.display_settings)
    teams = event.organiser.teams.count()
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "", "imprint_url": None}
    )
    assert event.display_settings == before
    save.assert_not_called()
    assert event.organiser.teams.count() == teams + 1
    team = event.organiser.teams.get(name=f"Team {event.name}")
    assert user in team.members.all()


def test_V2_021_BB_04(event, user):
    event.timezone = "Europe/Berlin"
    event.tz = ZoneInfo("Europe/Berlin")
    _control_team(user, event.organiser)
    deadline = event.cfp.deadline
    with pytest.raises(TypeError):
        domain.post_create_event(event, user=user, deadline="2027-01-01")
    assert event.cfp.deadline == deadline
    event.cfp.save.assert_not_called()


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_021_BB_05(event, user, mocker):
    _control_team(user, event.organiser)
    before = dict(event.display_settings)
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "", "imprint_url": None}
    )
    assert event.display_settings == before
    save.assert_not_called()


def test_V2_021_BB_06(event, user, mocker):
    _control_team(user, event.organiser)
    event.display_settings = {"header_pattern": ""}
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "topo", "imprint_url": None}
    )
    assert event.display_settings["header_pattern"] == "topo"
    save.assert_called_once_with(update_fields=["display_settings"])


def test_V2_021_BB_07(event, user, mocker):
    _control_team(user, event.organiser)
    event.display_settings = {"header_pattern": ""}
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event,
        user=user,
        display_settings={"header_pattern": "topo", "imprint_url": "https://example.org"},
    )
    assert event.display_settings["header_pattern"] == "topo"
    assert event.display_settings["imprint_url"] == "https://example.org"
    save.assert_called_once_with(update_fields=["display_settings"])
