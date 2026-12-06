# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-290` (`remove_team_member`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/team.py` (dòng 98–114)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_290_remove_team_member.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-290-WB-01 | `START → 1 → 2 → EXIT` | L111→thoát hàm (thoát vòng lặp) |
| P2 | V2-290-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT` | L111→L114 (lặp); L111→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-290-WB-01 | P1 | `test_V2_290_C2_loop_zero_times` | update_mock = MagicMock(); team, member, actor = _make_actors([]) | assert remove_team_member(team=team, member=member, actor=actor) is None; update_mock.assert_not_called() | L111→thoát hàm (thoát vòng lặp) | Pass |
| V2-290-WB-02 | P2 | `test_V2_290_C2_loop_one_and_multiple_times` | update_mock = MagicMock(); t1 = SimpleNamespace(pk=1); team1, member1, actor1 = _make_actors([t1]) (+5 thiết lập) | update_mock.assert_called_once_with(t1); assert update_mock.call_args_list == [call(t2), call(t3)] | L111→L114 (lặp); L111→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_290_remove_team_member.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_290_remove_team_member.py
"""V2-290 · remove_team_member — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock, call

from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import remove_team_member


def _make_actors(tokens):
    active_qs = MagicMock()
    active_qs.filter.return_value = tokens
    api_tokens = MagicMock()
    api_tokens.active.return_value = active_qs
    team = SimpleNamespace(members=MagicMock(), log_action=MagicMock(), events=[])
    member = SimpleNamespace(
        code="C2U",
        email="c2@example.com",
        get_display_name=lambda: "C2 User",
        api_tokens=api_tokens,
    )
    actor = SimpleNamespace(code="C2A")
    return team, member, actor


def test_V2_290_C2_loop_zero_times(monkeypatch):
    """Nhánh C2 #2: L111→thoát hàm (vòng lặp 0 lần)."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    team, member, actor = _make_actors([])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_not_called()


def test_V2_290_C2_loop_one_and_multiple_times(monkeypatch):
    """Nhánh C2 #1: L111→L114 (vòng lặp 1 lần và 2 lần)."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)

    t1 = SimpleNamespace(pk=1)
    team1, member1, actor1 = _make_actors([t1])
    remove_team_member(team=team1, member=member1, actor=actor1)
    update_mock.assert_called_once_with(t1)

    update_mock.reset_mock()
    t2, t3 = SimpleNamespace(pk=2), SimpleNamespace(pk=3)
    team2, member2, actor2 = _make_actors([t2, t3])
    remove_team_member(team=team2, member=member2, actor=actor2)
    assert update_mock.call_args_list == [call(t2), call(t3)]
```
