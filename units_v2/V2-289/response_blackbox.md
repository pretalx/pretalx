# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-289` (`accept_team_invite`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_289_accept_team_invite.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Invite | P1: tồn tại trong CSDL khi khóa select_for_update (first() trả về bản ghi invite hợp lệ) → chấp nhận lời mời và xóa invite; P2: không còn tồn tại trong CSDL (first() trả về None) → thoát sớm không tác động | không có (hàm không ném lỗi khi first() là None) |
| User | P1: đối tượng User hợp lệ → được thêm vào team.members và ghi log person=user | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-289-BB-01` | Phân hoạch | invite: P1; user: P1 | TeamInvite.objects.select_for_update(of=('self',)).with_team().filter(pk=10).first() trả về locked_invite có team hợp lệ | accept_team_invite(invite=stub(pk=10), user=user) | Trả về None; team.members.add(user), team.save(), team.organiser.log_action('pretalx.invite.orga.accept', person=user, orga=True), locked_invite.delete() đều được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-289-BB-02` | Phân hoạch | invite: P2; user: P1 | TeamInvite.objects.select_for_update(of=('self',)).with_team().filter(pk=99).first() trả về None | accept_team_invite(invite=stub(pk=99), user=user) | Trả về None; không gọi add, save, log_action, delete | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_289_accept_team_invite.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_289_accept_team_invite.py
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
```
