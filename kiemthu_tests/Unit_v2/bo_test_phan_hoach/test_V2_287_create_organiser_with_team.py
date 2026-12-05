"""V2-287 (create_organiser_with_team) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `users`, `name`, `slug` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-287 (create_organiser_with_team) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db import transaction
import pretalx.event.domain.organiser as org_mod
from pretalx.event.domain.organiser import create_organiser_with_team


def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    created_orgs = []

    class FakeOrganiser:
        def __init__(self, *, name, slug):
            self.name = name
            self.slug = slug
            self.full_clean = MagicMock()
            self.save = MagicMock()
            created_orgs.append(self)

    created_teams = []

    def fake_create_team(**kwargs):
        added = []
        team = SimpleNamespace(
            kwargs=kwargs,
            added=added,
            members=SimpleNamespace(add=MagicMock(side_effect=added.append)),
        )
        created_teams.append(team)
        return team

    monkeypatch.setattr(org_mod, "Organiser", FakeOrganiser)
    monkeypatch.setattr(
        org_mod, "Team", SimpleNamespace(objects=SimpleNamespace(create=fake_create_team))
    )
    return created_orgs, created_teams


def test_V2_287_BB_01_creates_organiser_team_and_adds_users(monkeypatch):
    _stub_deps(monkeypatch)
    u1, u2 = SimpleNamespace(id=1), SimpleNamespace(id=2)

    organiser, team = create_organiser_with_team(
        name="PyCon", slug="pycon", users=[u1, u2]
    )

    assert organiser.name == "PyCon"
    assert organiser.slug == "pycon"
    organiser.full_clean.assert_called_once_with()
    organiser.save.assert_called_once_with()
    assert team.kwargs == {
        "organiser": organiser,
        "name": "Team PyCon",
        "can_create_events": True,
        "can_change_teams": True,
        "can_change_organiser_settings": True,
    }
    assert team.added == [u1, u2]


def test_V2_287_BB_02_creates_organiser_team_with_empty_users(monkeypatch):
    _stub_deps(monkeypatch)

    organiser, team = create_organiser_with_team(name="PyCon", slug="pycon", users=[])

    organiser.full_clean.assert_called_once_with()
    organiser.save.assert_called_once_with()
    assert team.added == []
    team.members.add.assert_not_called()


@pytest.mark.xfail(
    strict=True,
    reason="NGHI LỖI: tham số mặc định users=None gây TypeError tại vòng lặp for user in users",
)
def test_V2_287_BB_03_default_users_none_should_create_empty_team(monkeypatch):
    _stub_deps(monkeypatch)

    organiser, team = create_organiser_with_team(name="PyCon", slug="pycon")

    assert organiser.slug == "pycon"
    assert team.added == []
