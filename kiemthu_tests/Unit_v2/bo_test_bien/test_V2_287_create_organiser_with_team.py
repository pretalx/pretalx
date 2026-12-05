"""V2-287 (create_organiser_with_team) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `users` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-287 (create_organiser_with_team) — Bộ test Giá trị biên & Cận biên
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db import transaction
import pretalx.event.domain.organiser as org_mod
from pretalx.event.domain.organiser import create_organiser_with_team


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


@pytest.mark.parametrize(
    "user_count",
    [0, 1, 2],
    ids=["V2-287-BB-04", "V2-287-BB-05", "V2-287-BB-06"],
)
def test_create_organiser_with_team_users_loop_boundaries(monkeypatch, user_count):
    _stub_deps(monkeypatch)
    users = [SimpleNamespace(id=i) for i in range(user_count)]

    organiser, team = create_organiser_with_team(
        name="Org", slug="org", users=users
    )

    assert organiser.name == "Org"
    assert team.added == users
    assert team.members.add.call_count == user_count
