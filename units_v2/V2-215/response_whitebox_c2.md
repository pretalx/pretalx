# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-215` (`SubmitterAccessCodeViewSet.perform_destroy`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/access_code.py` (dòng 51–56)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-215-WB-01 | `START → 1 → 2 → EXIT` | L52→L53 (Đúng) |
| P2 | V2-215-WB-02 | `START → 1 → 3 → EXIT` | L52→L56 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-215-WB-01 | P1 | `test_V2_215_C2_branch_L52_true_cannot_delete_raises` | can_delete_mock = MagicMock(return_value=False); super_destroy = MagicMock(); view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet) (+2 thiết lập) | Ném ngoại lệ (pytest.raises(exceptions.ValidationError, match='You cannot delete an access code that has been…; can_delete_mock.assert_called_once_with(instance); super_destroy.assert_not_called() | L52→L53 (Đúng) | Pass |
| V2-215-WB-02 | P2 | `test_V2_215_C2_branch_L52_false_can_delete_calls_super` | can_delete_mock = MagicMock(return_value=True); super_destroy = MagicMock(); view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet) (+2 thiết lập) | can_delete_mock.assert_called_once_with(instance); super_destroy.assert_called_once_with(instance) | L52→L56 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py
# V2-215 (SubmitterAccessCodeViewSet.perform_destroy) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import access_code as access_code_module
from pretalx.api.views.access_code import SubmitterAccessCodeViewSet
from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit


def test_V2_215_C2_branch_L52_true_cannot_delete_raises(monkeypatch):
    can_delete_mock = MagicMock(return_value=False)
    super_destroy = MagicMock()
    monkeypatch.setattr(access_code_module, "can_delete_access_code", can_delete_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    instance = SimpleNamespace(code="USED")

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an access code that has been used already.",
    ):
        view.perform_destroy(instance)

    can_delete_mock.assert_called_once_with(instance)
    super_destroy.assert_not_called()


def test_V2_215_C2_branch_L52_false_can_delete_calls_super(monkeypatch):
    can_delete_mock = MagicMock(return_value=True)
    super_destroy = MagicMock()
    monkeypatch.setattr(access_code_module, "can_delete_access_code", can_delete_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    instance = SimpleNamespace(code="UNUSED")

    view.perform_destroy(instance)

    can_delete_mock.assert_called_once_with(instance)
    super_destroy.assert_called_once_with(instance)
```
