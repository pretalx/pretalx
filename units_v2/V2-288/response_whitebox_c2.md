# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-288` (`speaker_access_events_for_user`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/queries/team.py` (dòng 9–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_288_speaker_access_events_for_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-288-WB-01 | `START → 1 → 3 → EXIT` | L12→L15 (Sai) |
| P2 | V2-288-WB-02 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-288-WB-01 | P1 | `test_c2_branch_administrator_false` | final_qs = object(); rev_res = MagicMock(); rev_res.values.return_value = [99] (+8 thiết lập) | assert speaker_access_events_for_user(user=user) is final_qs; fake_event.objects.all.assert_not_called(); assert fake_event.objects.filter.call_count == 2 (+1 assert) | L12→L15 (Sai) | Pass |
| V2-288-WB-02 | P2 | `test_c2_branch_administrator_true` | all_qs = object(); fake_event = SimpleNamespace(objects=SimpleNamespace(all=MagicMock(return_value=all_qs), …; user = SimpleNamespace(is_administrator=True, teams=SimpleNamespace(all=MagicMock())) | assert speaker_access_events_for_user(user=user) is all_qs; fake_event.objects.all.assert_called_once_with(); user.teams.all.assert_not_called() | L12→L13 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_288_speaker_access_events_for_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_288_speaker_access_events_for_user.py
# V2-288 (speaker_access_events_for_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.event.domain.queries.team as team_queries
from pretalx.event.domain.queries.team import speaker_access_events_for_user

pytestmark = pytest.mark.unit


def test_c2_branch_administrator_true(monkeypatch):
    # Phủ nhánh L12→L13 (Đúng)
    all_qs = object()
    fake_event = SimpleNamespace(
        objects=SimpleNamespace(all=MagicMock(return_value=all_qs), filter=MagicMock())
    )
    monkeypatch.setattr(team_queries, "Event", fake_event)
    user = SimpleNamespace(
        is_administrator=True, teams=SimpleNamespace(all=MagicMock())
    )

    assert speaker_access_events_for_user(user=user) is all_qs
    fake_event.objects.all.assert_called_once_with()
    user.teams.all.assert_not_called()


def test_c2_branch_administrator_false(monkeypatch):
    # Phủ nhánh L12→L15 (Sai)
    final_qs = object()
    rev_res = MagicMock()
    rev_res.values.return_value = [99]
    fin_res = MagicMock()
    fin_res.distinct.return_value = final_qs

    fake_event = SimpleNamespace(
        objects=SimpleNamespace(
            all=MagicMock(),
            filter=MagicMock(side_effect=[rev_res, fin_res]),
        )
    )
    monkeypatch.setattr(team_queries, "Event", fake_event)

    reviewer_teams = MagicMock()
    reviewer_teams.filter.return_value.values_list.return_value = []
    teams = MagicMock()
    teams.filter.side_effect = [
        MagicMock(values_list=MagicMock(return_value=[])),
        MagicMock(values_list=MagicMock(return_value=[])),
        reviewer_teams,
    ]
    user = SimpleNamespace(
        is_administrator=False,
        teams=SimpleNamespace(all=MagicMock(return_value=teams)),
    )

    assert speaker_access_events_for_user(user=user) is final_qs
    fake_event.objects.all.assert_not_called()
    assert fake_event.objects.filter.call_count == 2
    fin_res.distinct.assert_called_once_with()
```
