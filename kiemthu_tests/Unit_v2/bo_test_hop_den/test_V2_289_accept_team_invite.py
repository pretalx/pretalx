"""V2-289 (accept_team_invite) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): invite, user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.event.domain import team as team_domain

from pretalx.event.domain.team import accept_team_invite

def _patch_invite_queryset(monkeypatch, locked_invite):
    qs = MagicMock()
    qs.select_for_update.return_value = qs
    qs.with_team.return_value = qs
    qs.filter.return_value = qs
    qs.first.return_value = locked_invite
    monkeypatch.setattr(team_domain.TeamInvite, "objects", qs)
    return qs

def test_V2_289_BB_01_accept_existing_invite(monkeypatch):
    """V2-289-BB-01: invite tồn tại trong CSDL -> thêm user, lưu team, ghi log, xóa invite."""
    team = SimpleNamespace(
        members=MagicMock(),
        save=MagicMock(),
        organiser=SimpleNamespace(log_action=MagicMock()),
    )
    locked_invite = SimpleNamespace(pk=10, team=team, delete=MagicMock())
    qs = _patch_invite_queryset(monkeypatch, locked_invite)

    user = SimpleNamespace(pk=1, email="member@example.com")
    result = accept_team_invite.__wrapped__(SimpleNamespace(pk=10), user=user)

    assert result is None
    qs.select_for_update.assert_called_once_with(of=("self",))
    qs.with_team.assert_called_once_with()
    qs.filter.assert_called_once_with(pk=10)
    team.members.add.assert_called_once_with(user)
    team.save.assert_called_once_with()
    team.organiser.log_action.assert_called_once_with(
        "pretalx.invite.orga.accept", person=user, orga=True
    )
    locked_invite.delete.assert_called_once_with()

def test_V2_289_BB_02_accept_missing_invite_noop(monkeypatch):
    """V2-289-BB-02: invite không còn tồn tại (first() is None) -> thoát sớm."""
    qs = _patch_invite_queryset(monkeypatch, None)
    input_invite = SimpleNamespace(pk=99, delete=MagicMock())
    user = SimpleNamespace(pk=2, email="other@example.com")

    result = accept_team_invite.__wrapped__(input_invite, user=user)

    assert result is None
    qs.filter.assert_called_once_with(pk=99)
    input_invite.delete.assert_not_called()
