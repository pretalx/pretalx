# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-333` (`EventReviewSettings.get`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/event.py` (dòng 337–346)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_333_EventReviewSettings_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-333-WB-01 | `START → 1 → 2 → EXIT` | L338→L339 (Đúng) |
| P2 | V2-333-WB-02 | `START → 1 → 3 → EXIT` | L338→L346 (Sai) |
| P3 | V2-333-WB-03 | `START → 1 → 3 → EXIT` | L338→L346 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-333-WB-01 | P1 | `test_v2_333_c2_branch_true_htmx_table_content` | view = EventReviewSettings(); view.table = 'TBL'; req = SimpleNamespace(get_full_path=lambda: '/review/?q=1') (+2 thiết lập) | assert out is resp; assert out['HX-Push-Url'] == '/review/?q=1' | L338→L339 (Đúng) | Pass |
| V2-333-WB-02 | P2 | `test_v2_333_c2_branch_false_not_htmx` | view = EventReviewSettings(); req = SimpleNamespace(); super_mock = MagicMock(return_value='SUPER') | assert view.get(req, 'x', y=1) == 'SUPER'; super_mock.assert_called_once_with(req, 'x', y=1) | L338→L346 (Sai) | Pass |
| V2-333-WB-03 | P3 | `test_v2_333_c2_branch_false_wrong_target` | view = EventReviewSettings(); req = SimpleNamespace(); super_mock = MagicMock(return_value='SUPER') | assert view.get(req) == 'SUPER'; super_mock.assert_called_once_with(req) | L338→L346 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_333_EventReviewSettings_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_333_EventReviewSettings_get.py
# V2-333 (EventReviewSettings.get) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import HttpResponse

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventReviewSettings

pytestmark = pytest.mark.unit


def test_v2_333_c2_branch_true_htmx_table_content(monkeypatch):
    """Nhánh C2: L338→L339 (Đúng) - is_htmx và target bắt đầu bằng 'table-content'."""
    view = EventReviewSettings()
    view.table = "TBL"
    req = SimpleNamespace(get_full_path=lambda: "/review/?q=1")
    resp = HttpResponse("ok")

    monkeypatch.setattr(event_views, "is_htmx", lambda r: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda r: "table-content-1")
    monkeypatch.setattr(event_views, "render", MagicMock(return_value=resp))

    out = view.get(req)
    assert out is resp
    assert out["HX-Push-Url"] == "/review/?q=1"


def test_v2_333_c2_branch_false_not_htmx(monkeypatch):
    """Nhánh C2: L338→L346 (Sai) - is_htmx là False."""
    view = EventReviewSettings()
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER")

    monkeypatch.setattr(event_views, "is_htmx", lambda r: False)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    assert view.get(req, "x", y=1) == "SUPER"
    super_mock.assert_called_once_with(req, "x", y=1)


def test_v2_333_c2_branch_false_wrong_target(monkeypatch):
    """Nhánh C2: L338→L346 (Sai) - is_htmx là True nhưng target không khớp tiền tố."""
    view = EventReviewSettings()
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER")

    monkeypatch.setattr(event_views, "is_htmx", lambda r: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda r: "other")
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    assert view.get(req) == "SUPER"
    super_mock.assert_called_once_with(req)
```
