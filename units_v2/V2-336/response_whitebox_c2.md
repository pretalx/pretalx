# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-336` (`EventWizard.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/event.py` (dòng 650–656)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_336_EventWizard_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-336-WB-01 | `START → 1 → 3 → EXIT` | L653→L656 (Sai) |
| P2 | V2-336-WB-02 | `START → 1 → 2 → 3 → EXIT` | L653→L654 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-336-WB-01 | P1 | `test_v2_336_c2_branch_false_tz_absent` | view = EventWizard(); view.storage = SimpleNamespace(get_step_data=lambda step: None); view.get_form_prefix = lambda step: 'loc' (+2 thiết lập) | assert view.post('arg') == 'POST_OK'; activate_mock.assert_not_called(); super_mock.assert_called_once_with('arg') | L653→L656 (Sai) | Pass |
| V2-336-WB-02 | P2 | `test_v2_336_c2_branch_true_tz_present` | view = EventWizard(); view.storage = SimpleNamespace(get_step_data=lambda step: {'loc-timezone': 'UTC'}); view.get_form_prefix = lambda step: 'loc' (+2 thiết lập) | assert view.post('arg', k=1) == 'POST_OK'; activate_mock.assert_called_once_with('UTC'); super_mock.assert_called_once_with('arg', k=1) | L653→L654 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_336_EventWizard_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_336_EventWizard_post.py
# V2-336 (EventWizard.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit


def test_v2_336_c2_branch_true_tz_present(monkeypatch):
    """Nhánh C2: L653→L654 (Đúng) - tz truthy -> gọi timezone.activate(tz) và super().post."""
    view = EventWizard()
    view.storage = SimpleNamespace(
        get_step_data=lambda step: {"loc-timezone": "UTC"}
    )
    view.get_form_prefix = lambda step: "loc"

    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="POST_OK")
    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    assert view.post("arg", k=1) == "POST_OK"
    activate_mock.assert_called_once_with("UTC")
    super_mock.assert_called_once_with("arg", k=1)


def test_v2_336_c2_branch_false_tz_absent(monkeypatch):
    """Nhánh C2: L653→L656 (Sai) - tz falsy -> bỏ qua timezone.activate, gọi super().post."""
    view = EventWizard()
    view.storage = SimpleNamespace(get_step_data=lambda step: None)
    view.get_form_prefix = lambda step: "loc"

    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="POST_OK")
    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    assert view.post("arg") == "POST_OK"
    activate_mock.assert_not_called()
    super_mock.assert_called_once_with("arg")
```
