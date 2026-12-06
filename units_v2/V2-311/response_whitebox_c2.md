# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-311` (`can_view_speaker_names`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/rules.py` (dòng 8–18)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_311_can_view_speaker_names.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-311-WB-01 | `START → 1 → 3 → EXIT` | L14→L16 (Sai) |
| P2 | V2-311-WB-02 | `START → 1 → 3 → EXIT` | L14→L16 (Sai) |
| P3 | V2-311-WB-03 | `START → 1 → 3 → EXIT` | L14→L16 (Sai) |
| P4 | V2-311-WB-04 | `START → 1 → 2 → EXIT` | L14→L15 (Đúng) |
| P5 | V2-311-WB-05 | `START → 1 → 3 → EXIT` | L14→L16 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-311-WB-01 | P1 | `test_can_view_speaker_names_branches[teams2-phase2-True]` | Tham số (teams, phase, expected) = ([SimpleNamespace(force_hide_speaker_names=True)], SimpleNamespace(can_see_speaker_names=True), False); event = SimpleNamespace(active_review_phase=phase); obj = SimpleNamespace(event=… | assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L16 (Sai) | Pass |
| V2-311-WB-02 | P2 | `test_can_view_speaker_names_branches[teams3-phase3-False]` | Tham số (teams, phase, expected) = ([SimpleNamespace(force_hide_speaker_names=False)], SimpleNamespace(can_see_speaker_names=True), True); event = SimpleNamespace(active_review_phase=phase); obj = SimpleNamespace(event=… | assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L16 (Sai) | Pass |
| V2-311-WB-03 | P3 | `test_can_view_speaker_names_branches[teams4-None-False]` | Tham số (teams, phase, expected) = ([], SimpleNamespace(can_see_speaker_names=True), True); event = SimpleNamespace(active_review_phase=phase); obj = SimpleNamespace(event=event) | assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L16 (Sai) | Pass |
| V2-311-WB-04 | P4 | `test_can_view_speaker_names_branches[teams0-phase0-False]` | Tham số (teams, phase, expected) = ([], SimpleNamespace(can_see_speaker_names=False), False); event = SimpleNamespace(active_review_phase=phase); obj = SimpleNamespace(event=event) | assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L15 (Đúng) | Pass |
| V2-311-WB-05 | P5 | `test_can_view_speaker_names_branches[teams1-phase1-True]` | Tham số (teams, phase, expected) = ([], None, False); event = SimpleNamespace(active_review_phase=phase); obj = SimpleNamespace(event=event) | assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L16 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_311_can_view_speaker_names.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_311_can_view_speaker_names.py
# U213 (can_view_speaker_names) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.domain.queries import team as team_queries
from pretalx.orga.rules import can_view_speaker_names


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("teams", "phase", "expected"),
    (
        ([SimpleNamespace(force_hide_speaker_names=True)], SimpleNamespace(can_see_speaker_names=True), False),
        ([SimpleNamespace(force_hide_speaker_names=False)], SimpleNamespace(can_see_speaker_names=True), True),
        ([], SimpleNamespace(can_see_speaker_names=True), True),
        ([], SimpleNamespace(can_see_speaker_names=False), False),
        ([], None, False),
    ),
)
def test_can_view_speaker_names_branches(monkeypatch, teams, phase, expected):
    event = SimpleNamespace(active_review_phase=phase)
    obj = SimpleNamespace(event=event)
    monkeypatch.setattr(
        team_queries, "user_reviewer_teams_in_event", lambda user, ev: teams
    )

    assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected
```
