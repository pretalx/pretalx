# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-335` (`EventWizard.dispatch`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/event.py` (dòng 615–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_335_EventWizard_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-335-WB-01 | `START → 1 → 3 → EXIT` | L616→L618 (Sai) |
| P2 | V2-335-WB-02 | `START → 1 → 3 → EXIT` | L616→L618 (Sai) |
| P3 | V2-335-WB-03 | `START → 1 → 2 → EXIT` | L616→L617 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-335-WB-01 | P1 | `test_v2_335_c2_branch_false_no_permission` | view = EventWizard(); view.has_permission = lambda: False; view.organisers = SimpleNamespace(exists=lambda: False) (+2 thiết lập) | assert view.dispatch(req, 'a', b=2) == 'OK'; super_mock.assert_called_once_with(req, 'a', b=2) | L616→L618 (Sai) | Pass |
| V2-335-WB-02 | P2 | `test_v2_335_c2_branch_false_organisers_exist` | view = EventWizard(); view.has_permission = lambda: True; view.organisers = SimpleNamespace(exists=lambda: True) (+2 thiết lập) | assert view.dispatch(req) == 'OK'; super_mock.assert_called_once_with(req) | L616→L618 (Sai) | Pass |
| V2-335-WB-03 | P3 | `test_v2_335_c2_branch_true_raises_permission_denied` | view = EventWizard(); view.has_permission = lambda: True; view.organisers = SimpleNamespace(exists=lambda: False) (+1 thiết lập) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | L616→L617 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_335_EventWizard_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_335_EventWizard_dispatch.py
# V2-335 (EventWizard.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import PermissionDenied

from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit


def test_v2_335_c2_branch_true_raises_permission_denied():
    """Nhánh C2: L616→L617 (Đúng) - has_permission() True và not organisers.exists() True."""
    view = EventWizard()
    view.has_permission = lambda: True
    view.organisers = SimpleNamespace(exists=lambda: False)

    with pytest.raises(PermissionDenied):
        view.dispatch(SimpleNamespace())


def test_v2_335_c2_branch_false_no_permission(monkeypatch):
    """Nhánh C2: L616→L618 (Sai) - has_permission() là False."""
    view = EventWizard()
    view.has_permission = lambda: False
    view.organisers = SimpleNamespace(exists=lambda: False)
    super_mock = MagicMock(return_value="OK")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.dispatch(req, "a", b=2) == "OK"
    super_mock.assert_called_once_with(req, "a", b=2)


def test_v2_335_c2_branch_false_organisers_exist(monkeypatch):
    """Nhánh C2: L616→L618 (Sai) - has_permission() True nhưng organisers.exists() True."""
    view = EventWizard()
    view.has_permission = lambda: True
    view.organisers = SimpleNamespace(exists=lambda: True)
    super_mock = MagicMock(return_value="OK")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.dispatch(req) == "OK"
    super_mock.assert_called_once_with(req)
```
