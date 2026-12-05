"""V2-168 (create_team_invite) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `email` so với `team.members` & `team.invites` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-168 (create_team_invite) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.domain import team as team_domain

pytestmark = pytest.mark.unit


def _qs(emails):
    lowered = {e.lower() for e in emails}
    return SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(
            exists=lambda: kw.get("email__iexact", "").lower() in lowered
        )
    )


def _make_team(members=(), invites=()):
    return SimpleNamespace(members=_qs(members), invites=_qs(invites))


def test_V2_168_BB_01(monkeypatch):
    created = []
    sent = []
    monkeypatch.setattr(
        team_domain.TeamInvite,
        "objects",
        SimpleNamespace(create=lambda **kw: created.append(kw)),
    )
    monkeypatch.setattr(team_domain, "send_team_invite", lambda inv: sent.append(inv))
    team = _make_team(members=["alice@example.com"])
    with pytest.raises(ValidationError, match="already a member"):
        team_domain.create_team_invite(team=team, email="ALICE@example.com")
    assert created == []
    assert sent == []


def test_V2_168_BB_02(monkeypatch):
    created = []
    sent = []
    monkeypatch.setattr(
        team_domain.TeamInvite,
        "objects",
        SimpleNamespace(create=lambda **kw: created.append(kw)),
    )
    monkeypatch.setattr(team_domain, "send_team_invite", lambda inv: sent.append(inv))
    team = _make_team(members=[], invites=["bob@example.com"])
    with pytest.raises(ValidationError, match="already been invited"):
        team_domain.create_team_invite(team=team, email="Bob@example.com")
    assert created == []
    assert sent == []


def test_V2_168_BB_03(monkeypatch):
    fake_invite = SimpleNamespace(pk=1, email="new@example.com")
    created = []
    sent = []

    def fake_create(**kw):
        created.append(kw)
        return fake_invite

    monkeypatch.setattr(
        team_domain.TeamInvite, "objects", SimpleNamespace(create=fake_create)
    )
    monkeypatch.setattr(team_domain, "send_team_invite", lambda inv: sent.append(inv))
    team = _make_team(members=[], invites=[])
    result = team_domain.create_team_invite(team=team, email="new@example.com")
    assert result is fake_invite
    assert created == [{"team": team, "email": "new@example.com"}]
    assert sent == [fake_invite]
