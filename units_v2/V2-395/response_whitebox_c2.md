# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-395` (`Submission.score_categories`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/submission.py` (dòng 626–633)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_395_Submission_score_categories.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-395-WB-01 | `START → 1 → 2 → 3 → EXIT` | L629→L630 (Đúng) |
| P2 | V2-395-WB-02 | `START → 1 → 3 → EXIT` | L629→L631 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-395-WB-01 | P1 | `test_V2_395_C2_L629_true_track_present` | track = object(); sub, score_categories, filtered_qs, ordered_qs = _make_submission(track); result = Submission.score_categories.func(sub) (+1 thiết lập) | assert result is ordered_qs; score_categories.filter.assert_called_once_with(expected_q, active=True); filtered_qs.order_by.assert_called_once_with('id') | L629→L630 (Đúng) | Pass |
| V2-395-WB-02 | P2 | `test_V2_395_C2_L629_false_track_none` | sub, score_categories, filtered_qs, ordered_qs = _make_submission(None); result = Submission.score_categories.func(sub) | assert result is ordered_qs; score_categories.filter.assert_called_once_with(models.Q(limit_tracks__isnull=True), active=True); filtered_qs.order_by.assert_called_once_with('id') | L629→L631 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_395_Submission_score_categories.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_395_Submission_score_categories.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db import models

from pretalx.submission.models.submission import Submission


def _make_submission(track):
    ordered_qs = object()
    filtered_qs = SimpleNamespace(order_by=MagicMock(return_value=ordered_qs))
    score_categories = SimpleNamespace(filter=MagicMock(return_value=filtered_qs))
    sub = SimpleNamespace(
        track=track,
        event=SimpleNamespace(score_categories=score_categories),
    )
    return sub, score_categories, filtered_qs, ordered_qs


def test_V2_395_C2_L629_true_track_present():
    """Phủ nhánh L629->L630 (Đúng): self.track có giá trị."""
    track = object()
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(track)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    expected_q = models.Q(limit_tracks__isnull=True) | models.Q(limit_tracks__in=[track])
    score_categories.filter.assert_called_once_with(expected_q, active=True)
    filtered_qs.order_by.assert_called_once_with("id")


def test_V2_395_C2_L629_false_track_none():
    """Phủ nhánh L629->L631 (Sai): self.track là None."""
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(None)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    score_categories.filter.assert_called_once_with(
        models.Q(limit_tracks__isnull=True), active=True
    )
    filtered_qs.order_by.assert_called_once_with("id")
```
