"""V2-287 (create_organiser_with_team) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): users
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name, slug, `name`, `slug`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.exceptions import ValidationError
from django.db import transaction
import pretalx.event.domain.organiser as org_mod
from pretalx.event.domain.organiser import create_organiser_with_team

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def test_V2_287_BB_07_invalid_name_raises_validation_error(monkeypatch):
    created_orgs, created_teams = _stub_deps(monkeypatch)
    orig_init = org_mod.Organiser.__init__

    def init_with_validation(self, *, name, slug):
        orig_init(self, name=name, slug=slug)
        if not name:
            self.full_clean.side_effect = ValidationError("Name is required")

    monkeypatch.setattr(org_mod.Organiser, "__init__", init_with_validation)

    with pytest.raises(ValidationError):
        create_organiser_with_team(name="", slug="pycon", users=[])

    created_orgs[0].save.assert_not_called()
    assert created_teams == []

def test_V2_287_BB_08_invalid_slug_raises_validation_error(monkeypatch):
    created_orgs, created_teams = _stub_deps(monkeypatch)
    orig_init = org_mod.Organiser.__init__

    def init_with_validation(self, *, name, slug):
        orig_init(self, name=name, slug=slug)
        if " " in slug or not slug:
            self.full_clean.side_effect = ValidationError("Invalid slug")

    monkeypatch.setattr(org_mod.Organiser, "__init__", init_with_validation)

    with pytest.raises(ValidationError):
        create_organiser_with_team(name="PyCon", slug="invalid slug", users=[])

    created_orgs[0].save.assert_not_called()
    assert created_teams == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _stub_deps_bva(monkeypatch):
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
    _stub_deps_bva(monkeypatch)
    users = [SimpleNamespace(id=i) for i in range(user_count)]

    organiser, team = create_organiser_with_team(
        name="Org", slug="org", users=users
    )

    assert organiser.name == "Org"
    assert team.added == users
    assert team.members.add.call_count == user_count
