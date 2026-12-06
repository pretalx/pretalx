# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-168` (`create_team_invite`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_168_create_team_invite.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách thành viên nhóm (team.members) | P1: chưa chứa địa chỉ email cần mời (so khớp không phân biệt hoa thường) | P2: đã chứa địa chỉ email cần mời → ném ValidationError |
| Danh sách lời mời nhóm (team.invites) | P1: chưa chứa địa chỉ email cần mời (so khớp không phân biệt hoa thường) | P2: đã chứa địa chỉ email cần mời → ném ValidationError |
| Địa chỉ email người được mời (email) | P1: chuỗi email hợp lệ dùng để đối chiếu không phân biệt hoa thường và tạo lời mời | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-168-BB-01` | Phân hoạch | team.members: P2; email: P1 | team.members có alice@example.com | create_team_invite(team=team, email='ALICE@example.com') | Ném ValidationError('This user is already a member of the team.'), không gọi TeamInvite.objects.create và send_team_invite | Đúng như kết quả mong đợi | **Pass** |
| `V2-168-BB-02` | Phân hoạch | team.members: P1; team.invites: P2; email: P1 | team.members không có bob@example.com; team.invites đã có bob@example.com | create_team_invite(team=team, email='Bob@example.com') | Ném ValidationError('This user has already been invited to the team.'), không gọi TeamInvite.objects.create và send_team_invite | Đúng như kết quả mong đợi | **Pass** |
| `V2-168-BB-03` | Phân hoạch | team.members: P1; team.invites: P1; email: P1 | team.members và team.invites đều không có new@example.com | create_team_invite(team=team, email='new@example.com') | Tạo invite qua TeamInvite.objects.create(team=team, email='new@example.com'), gọi send_team_invite(invite) và trả về invite | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_168_create_team_invite.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_168_create_team_invite.py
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
```
