# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-289` (`accept_team_invite`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/team.py` (dòng 69–83)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_289_accept_team_invite.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-289-WB-01 | `START → 1 → 2 → EXIT` | L77→L78 (Đúng) |
| P2 | V2-289-WB-02 | `START → 1 → 3 → EXIT` | L77→L79 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-289-WB-01 | P1 | `test_V2_289_C2_branch_L77_true_invite_is_none` | _patch_invite_objects(monkeypatch, None); invite = SimpleNamespace(pk=1, delete=MagicMock()); user = SimpleNamespace(pk=10) | assert accept_team_invite.__wrapped__(invite, user=user) is None; invite.delete.assert_not_called() | L77→L78 (Đúng) | Pass |
| V2-289-WB-02 | P2 | `test_V2_289_C2_branch_L77_false_invite_exists` | team = SimpleNamespace(members=MagicMock(), save=MagicMock(), organiser=SimpleNamespace(l…; locked_invite = SimpleNamespace(pk=2, team=team, delete=MagicMock()); _patch_invite_objects(monkeypatch, locked_invite) (+1 thi… | assert accept_team_invite.__wrapped__(SimpleNamespace(pk=2), user=user) is None; team.members.add.assert_called_once_with(user); team.save.assert_called_once_with() (+2 assert) | L77→L79 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_289_accept_team_invite.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_289_accept_team_invite.py
"""V2-289 · accept_team_invite — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import accept_team_invite


def _patch_invite_objects(monkeypatch, first_result):
    qs = MagicMock()
    qs.select_for_update.return_value = qs
    qs.with_team.return_value = qs
    qs.filter.return_value = qs
    qs.first.return_value = first_result
    monkeypatch.setattr(team_domain.TeamInvite, "objects", qs)
    return qs


def test_V2_289_C2_branch_L77_true_invite_is_none(monkeypatch):
    """Nhánh C2 #1: L77→L78 (Đúng: invite is None -> return sớm)."""
    _patch_invite_objects(monkeypatch, None)
    invite = SimpleNamespace(pk=1, delete=MagicMock())
    user = SimpleNamespace(pk=10)

    assert accept_team_invite.__wrapped__(invite, user=user) is None
    invite.delete.assert_not_called()


def test_V2_289_C2_branch_L77_false_invite_exists(monkeypatch):
    """Nhánh C2 #2: L77→L79 (Sai: invite tồn tại -> add, save, log_action, delete)."""
    team = SimpleNamespace(
        members=MagicMock(),
        save=MagicMock(),
        organiser=SimpleNamespace(log_action=MagicMock()),
    )
    locked_invite = SimpleNamespace(pk=2, team=team, delete=MagicMock())
    _patch_invite_objects(monkeypatch, locked_invite)
    user = SimpleNamespace(pk=20)

    assert accept_team_invite.__wrapped__(SimpleNamespace(pk=2), user=user) is None
    team.members.add.assert_called_once_with(user)
    team.save.assert_called_once_with()
    team.organiser.log_action.assert_called_once_with(
        "pretalx.invite.orga.accept", person=user, orga=True
    )
    locked_invite.delete.assert_called_once_with()
```
