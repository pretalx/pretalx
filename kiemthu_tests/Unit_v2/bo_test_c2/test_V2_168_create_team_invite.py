# V2-168 (create_team_invite) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.domain import team as team_domain

pytestmark = pytest.mark.unit


def _make_team(member_exists=False, invite_exists=False):
    return SimpleNamespace(
        members=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(exists=lambda: member_exists)
        ),
        invites=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(exists=lambda: invite_exists)
        ),
    )


def test_c2_branch_member_exists(monkeypatch):
    # Phủ nhánh 1: L59->L60 (Đúng)
    team = _make_team(member_exists=True, invite_exists=False)
    with pytest.raises(ValidationError):
        team_domain.create_team_invite(team=team, email="a@example.com")


def test_c2_branch_not_member_invite_exists(monkeypatch):
    # Phủ nhánh 2: L59->L61 (Sai) và nhánh 3: L61->L62 (Đúng)
    team = _make_team(member_exists=False, invite_exists=True)
    with pytest.raises(ValidationError):
        team_domain.create_team_invite(team=team, email="b@example.com")


def test_c2_branch_not_member_not_invited(monkeypatch):
    # Phủ nhánh 2: L59->L61 (Sai) và nhánh 4: L61->L63 (Sai)
    fake_invite = SimpleNamespace(pk=42)
    sent = []
    monkeypatch.setattr(
        team_domain.TeamInvite,
        "objects",
        SimpleNamespace(create=lambda **kw: fake_invite),
    )
    monkeypatch.setattr(team_domain, "send_team_invite", lambda inv: sent.append(inv))
    team = _make_team(member_exists=False, invite_exists=False)
    res = team_domain.create_team_invite(team=team, email="c@example.com")
    assert res is fake_invite
    assert sent == [fake_invite]
