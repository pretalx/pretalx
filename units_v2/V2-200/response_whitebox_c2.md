# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-200` (`can_view_reviewer_names`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/rules.py` (dòng 122–129)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_200_can_view_reviewer_names.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-200-WB-01 | `START → 1 → 2 → EXIT` | L125→L126 (Đúng) |
| P2 | V2-200-WB-02 | `START → 1 → 3 → 4 → EXIT` | L125→L127 (Sai); L127→L128 (Đúng) |
| P3 | V2-200-WB-03 | `START → 1 → 3 → 5 → EXIT` | L125→L127 (Sai); L127→L129 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-200-WB-01 | P1 | `test_can_view_reviewer_names_branches[None-False]` | Tham số (phase, expected) = (None, False); obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase)) | assert can_view_reviewer_names(None, obj) is expected | L125→L126 (Đúng) | Pass |
| V2-200-WB-02 | P2 | `test_can_view_reviewer_names_branches[phase1-True]` | Tham số (phase, expected) = (SimpleNamespace(can_see_reviewer_names=True), True); obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase)) | assert can_view_reviewer_names(None, obj) is expected | L125→L127 (Sai); L127→L128 (Đúng) | Pass |
| V2-200-WB-03 | P3 | `test_can_view_reviewer_names_branches[phase2-False]` | Tham số (phase, expected) = (SimpleNamespace(can_see_reviewer_names=False), False); obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase)) | assert can_view_reviewer_names(None, obj) is expected | L125→L127 (Sai); L127→L129 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_200_can_view_reviewer_names.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_200_can_view_reviewer_names.py
# U400 (can_view_reviewer_names) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.submission.enums import SubmissionStates
from pretalx.submission.rules import (
    can_be_removed,
    can_view_reviewer_names,
    reviewer_can_create_tags,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("phase", "expected"),
    (
        (None, False),
        (SimpleNamespace(can_see_reviewer_names=True), True),
        (SimpleNamespace(can_see_reviewer_names=False), False),
    ),
)
def test_can_view_reviewer_names_branches(phase, expected):
    obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase))

    assert can_view_reviewer_names(None, obj) is expected
```
