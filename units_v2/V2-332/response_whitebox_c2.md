# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-332` (`EventDashboardView.reviews_missing`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 195–203)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_332_EventDashboardView_reviews_missing.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-332-WB-01 | `START → 1 → 2 → EXIT` | L199→L200 (Đúng) |
| P2 | V2-332-WB-02 | `START → 1 → 3 → EXIT` | L199→L201 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-332-WB-01 | P1 | `test_v2_332_c2_branch_true_not_reviewer` | view = EventDashboardView(); view.request = SimpleNamespace(user='U', event='E'); unreviewed_mock = MagicMock() | assert view.reviews_missing == 0; unreviewed_mock.assert_not_called() | L199→L200 (Đúng) | Pass |
| V2-332-WB-02 | P2 | `test_v2_332_c2_branch_false_is_reviewer` | view = EventDashboardView(); view.request = SimpleNamespace(user='U', event='E'); unreviewed_mock = MagicMock(return_value=SimpleNamespace(count=lambda: 3)) | assert view.reviews_missing == 3; unreviewed_mock.assert_called_once_with('E', 'U') | L199→L201 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_332_EventDashboardView_reviews_missing.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_332_EventDashboardView_reviews_missing.py
# V2-332 (EventDashboardView.reviews_missing) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import dashboard as dashboard_views
from pretalx.orga.views.dashboard import EventDashboardView

pytestmark = pytest.mark.unit


def test_v2_332_c2_branch_true_not_reviewer(monkeypatch):
    """Nhánh C2: L199→L200 (Đúng) - not is_reviewer là True -> trả về 0."""
    view = EventDashboardView()
    view.request = SimpleNamespace(user="U", event="E")
    unreviewed_mock = MagicMock()
    monkeypatch.setattr(dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [])
    monkeypatch.setattr(dashboard_views, "unreviewed_submissions_for_user", unreviewed_mock)

    assert view.reviews_missing == 0
    unreviewed_mock.assert_not_called()


def test_v2_332_c2_branch_false_is_reviewer(monkeypatch):
    """Nhánh C2: L199→L201 (Sai) - not is_reviewer là False -> gọi unreviewed_submissions_for_user().count()."""
    view = EventDashboardView()
    view.request = SimpleNamespace(user="U", event="E")
    monkeypatch.setattr(dashboard_views, "user_reviewer_teams_in_event", lambda u, e: ["team1"])
    unreviewed_mock = MagicMock(return_value=SimpleNamespace(count=lambda: 3))
    monkeypatch.setattr(dashboard_views, "unreviewed_submissions_for_user", unreviewed_mock)

    assert view.reviews_missing == 3
    unreviewed_mock.assert_called_once_with("E", "U")
```
