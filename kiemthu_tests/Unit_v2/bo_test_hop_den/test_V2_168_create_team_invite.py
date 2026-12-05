"""V2-168 (create_team_invite) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): email so với team.members & team.invites
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
