# V2-287 (create_organiser_with_team) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db import transaction
import pretalx.event.domain.organiser as org_mod
from pretalx.event.domain.organiser import create_organiser_with_team

pytestmark = pytest.mark.unit


def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    class FakeOrganiser:
        def __init__(self, *, name, slug):
            self.name = name
            self.slug = slug
            self.full_clean = MagicMock()
            self.save = MagicMock()

    def fake_create_team(**kwargs):
        added = []
        return SimpleNamespace(
            kwargs=kwargs,
            added=added,
            members=SimpleNamespace(add=MagicMock(side_effect=added.append)),
        )

    monkeypatch.setattr(org_mod, "Organiser", FakeOrganiser)
    monkeypatch.setattr(
        org_mod, "Team", SimpleNamespace(objects=SimpleNamespace(create=fake_create_team))
    )


def test_c2_loop_zero_iterations(monkeypatch):
    # Phủ nhánh L24→L26 (thoát vòng lặp ngay, 0 lần)
    _stub_deps(monkeypatch)

    organiser, team = create_organiser_with_team(name="Org", slug="org", users=[])

    assert organiser.slug == "org"
    assert team.added == []


def test_c2_loop_one_and_two_iterations(monkeypatch):
    # Phủ nhánh L24→L25 (lặp 1 lần và 2 lần) rồi L24→L26 (thoát vòng lặp)
    _stub_deps(monkeypatch)
    u1, u2 = SimpleNamespace(id=1), SimpleNamespace(id=2)

    _, team1 = create_organiser_with_team(name="Org1", slug="org1", users=[u1])
    assert team1.added == [u1]

    _, team2 = create_organiser_with_team(name="Org2", slug="org2", users=[u1, u2])
    assert team2.added == [u1, u2]
