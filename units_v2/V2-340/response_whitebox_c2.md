# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-340` (`ComposeMailBaseView.handle_task_success`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/mails.py` (dòng 446–459)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_340_ComposeMailBaseView_handle_task_success.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-340-WB-01 | `START → 1 → 2 → EXIT` | L449→L450 (Đúng) |
| P2 | V2-340-WB-02 | `START → 1 → EXIT` | L449→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-340-WB-01 | P1 | `test_v2_340_c2_branch_true_has_render_failures` | view = ComposeMailBaseView(); req = SimpleNamespace(); super_mock = MagicMock() (+2 thiết lập) | super_mock.assert_called_once_with(req, {'render_failures': 2}); warn_mock.assert_called_once_with(req, 'Could not generate 2 emails, most likely because their sessions have … | L449→L450 (Đúng) | Pass |
| V2-340-WB-02 | P2 | `test_v2_340_c2_branch_false_no_render_failures` | view = ComposeMailBaseView(); req = SimpleNamespace(); super_mock = MagicMock() (+2 thiết lập) | super_mock.assert_called_once_with(req, {}); warn_mock.assert_not_called() | L449→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_340_ComposeMailBaseView_handle_task_success.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_340_ComposeMailBaseView_handle_task_success.py
# V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.utils.translation import override

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

pytestmark = pytest.mark.unit


def test_v2_340_c2_branch_true_has_render_failures(monkeypatch):
    """Nhánh C2: L449→L450 (Đúng) - render_failures truthy -> gọi messages.warning."""
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    with override("en"):
        view.handle_task_success(req, {"render_failures": 2})

    super_mock.assert_called_once_with(req, {"render_failures": 2})
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.",
    )


def test_v2_340_c2_branch_false_no_render_failures(monkeypatch):
    """Nhánh C2: L449→thoát hàm (Sai) - render_failures == 0 -> không gọi messages.warning."""
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    view.handle_task_success(req, {})

    super_mock.assert_called_once_with(req, {})
    warn_mock.assert_not_called()
```
