# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-168` (`create_team_invite`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/team.py` (dòng 58–65)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_168_create_team_invite.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-168-WB-01 | `START → 1 → 2 → EXIT` | L59→L60 (Đúng) |
| P2 | V2-168-WB-02 | `START → 1 → 3 → 4 → EXIT` | L59→L61 (Sai); L61→L62 (Đúng) |
| P3 | V2-168-WB-03 | `START → 1 → 3 → 5 → EXIT` | L59→L61 (Sai); L61→L63 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-168-WB-01 | P1 | `test_c2_branch_member_exists` | team = _make_team(member_exists=True, invite_exists=False); team_domain.create_team_invite(team=team, email='a@example.com') | Ném ngoại lệ (pytest.raises(ValidationError)) | L59→L60 (Đúng) | Pass |
| V2-168-WB-02 | P2 | `test_c2_branch_not_member_invite_exists` | team = _make_team(member_exists=False, invite_exists=True); team_domain.create_team_invite(team=team, email='b@example.com') | Ném ngoại lệ (pytest.raises(ValidationError)) | L59→L61 (Sai); L61→L62 (Đúng) | Pass |
| V2-168-WB-03 | P3 | `test_c2_branch_not_member_not_invited` | fake_invite = SimpleNamespace(pk=42); sent = []; team = _make_team(member_exists=False, invite_exists=False) (+1 thiết lập) | assert res is fake_invite; assert sent == [fake_invite] | L59→L61 (Sai); L61→L63 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_168_create_team_invite.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_168_create_team_invite.py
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
```
