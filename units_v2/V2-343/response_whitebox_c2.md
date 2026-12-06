# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-343` (`TeamView.form_handler`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 150–153)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_343_TeamView_form_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-343-WB-01 | `START → 1 → 2 → EXIT` | L151→L152 (Đúng) |
| P2 | V2-343-WB-02 | `START → 1 → 3 → EXIT` | L151→L153 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-343-WB-01 | P1 | `test_c2_branch_L151_to_L152_true` | sentinel = object(); super_mock = MagicMock(); view = TeamView() (+4 thiết lập) | assert result is sentinel; view.invite_form_handler.assert_called_once_with(req); super_mock.assert_not_called() | L151→L152 (Đúng) | Pass |
| V2-343-WB-02 | P2 | `test_c2_branch_L151_to_L153_false` | sentinel = object(); super_mock = MagicMock(return_value=sentinel); view = TeamView() (+4 thiết lập) | assert result is sentinel; super_mock.assert_called_once_with(req, 10, extra=True); view.invite_form_handler.assert_not_called() | L151→L153 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_343_TeamView_form_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_343_TeamView_form_handler.py
# V2-343 (TeamView.form_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.common.views.generic import OrgaCRUDView
from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit


def test_c2_branch_L151_to_L152_true(monkeypatch):
    """Phủ nhánh L151->L152 (Đúng): action == 'update' và POST['form'] == 'invite'."""
    sentinel = object()
    super_mock = MagicMock()
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock(return_value=sentinel)
    req = SimpleNamespace(POST={"form": "invite"})

    result = view.form_handler(req)

    assert result is sentinel
    view.invite_form_handler.assert_called_once_with(req)
    super_mock.assert_not_called()


def test_c2_branch_L151_to_L153_false(monkeypatch):
    """Phủ nhánh L151->L153 (Sai): không thỏa điều kiện -> gọi super().form_handler."""
    sentinel = object()
    super_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock()
    req = SimpleNamespace(POST={})

    result = view.form_handler(req, 10, extra=True)

    assert result is sentinel
    super_mock.assert_called_once_with(req, 10, extra=True)
    view.invite_form_handler.assert_not_called()
```
