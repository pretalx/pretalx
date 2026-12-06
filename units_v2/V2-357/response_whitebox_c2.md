# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-357` (`SubmissionStats.raw_submission_timeline_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 1088–1112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-357-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → EXIT` | L1100→L1101 (Đúng) |
| P2 | V2-357-WB-02 | `START → 1 → EXIT` | L1100→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-357-WB-01 | P1 | `test_V2_357_c2_multiple_dates_true_branch` | view = SimpleNamespace(submissions=[SimpleNamespace(id=10), SimpleNamespace(id=11)], requ…; result = SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats) | assert result == [{'x': '2026-06-01', 'y': 1}, {'x': '2026-06-02', 'y': 0}, {'x': '2026-06-03', 'y': 1}] | L1100→L1101 (Đúng) | Pass |
| V2-357-WB-02 | P2 | `test_V2_357_c2_single_or_zero_dates_false_branch` | view = SimpleNamespace(submissions=[SimpleNamespace(id=10)], request=SimpleNamespace(even… | assert SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats) is None | L1100→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_357_SubmissionStats_raw_submission_timeline_data.py
# V2-357 (SubmissionStats.raw_submission_timeline_data) — Bộ test Hộp trắng (C2)
from datetime import datetime, timezone
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionStats


pytestmark = pytest.mark.unit


def test_V2_357_c2_multiple_dates_true_branch(monkeypatch):
    """Phủ nhánh L1100->L1101 (Đúng): len(dates) > 1."""
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: "sub_ct",
    )
    monkeypatch.setattr(
        submission_views.ActivityLog.objects,
        "filter",
        lambda **kwargs: [
            SimpleNamespace(timestamp=datetime(2026, 6, 1, 10, 0, tzinfo=timezone.utc)),
            SimpleNamespace(timestamp=datetime(2026, 6, 3, 10, 0, tzinfo=timezone.utc)),
        ],
    )
    view = SimpleNamespace(
        submissions=[SimpleNamespace(id=10), SimpleNamespace(id=11)],
        request=SimpleNamespace(event=SimpleNamespace(tz=timezone.utc)),
    )

    result = SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats)
    assert result == [
        {"x": "2026-06-01", "y": 1},
        {"x": "2026-06-02", "y": 0},
        {"x": "2026-06-03", "y": 1},
    ]


def test_V2_357_c2_single_or_zero_dates_false_branch(monkeypatch):
    """Phủ nhánh L1100->thoát hàm (Sai): len(dates) <= 1."""
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: "sub_ct",
    )
    monkeypatch.setattr(
        submission_views.ActivityLog.objects,
        "filter",
        lambda **kwargs: [
            SimpleNamespace(timestamp=datetime(2026, 6, 1, 10, 0, tzinfo=timezone.utc)),
        ],
    )
    view = SimpleNamespace(
        submissions=[SimpleNamespace(id=10)],
        request=SimpleNamespace(event=SimpleNamespace(tz=timezone.utc)),
    )

    assert SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats) is None
```
