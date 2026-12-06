# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-252` (`FetchModeMixin.get_queryset`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/models/managers.py` (dòng 13–17)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_252_FetchModeMixin_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-252-WB-01 | `START → 1 → 2 → 3 → EXIT` | L15→L16 (Đúng) |
| P2 | V2-252-WB-02 | `START → 1 → 3 → EXIT` | L15→L17 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-252-WB-01 | P1 | `test_fetch_mode_mixin_get_queryset_true_branch` | raised_qs = object(); qs = MagicMock(); qs.fetch_mode.return_value = raised_qs | assert _make_manager(qs).get_queryset() is raised_qs; qs.fetch_mode.assert_called_once_with(models.FETCH_RAISE) | L15→L16 (Đúng) | Pass |
| V2-252-WB-02 | P2 | `test_fetch_mode_mixin_get_queryset_false_branch` | qs = MagicMock() | assert _make_manager(qs).get_queryset() is qs; qs.fetch_mode.assert_not_called() | L15→L17 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_252_FetchModeMixin_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_252_FetchModeMixin_get_queryset.py
# V2-252 (FetchModeMixin.get_queryset) — Bộ test Hộp trắng (C2)
from unittest.mock import MagicMock
import pytest
from django.db import models

from pretalx.common.models import managers
from pretalx.common.models.managers import FetchModeMixin

pytestmark = pytest.mark.unit


def _make_manager(qs):
    class _Base:
        def get_queryset(self):
            return qs

    class _Manager(FetchModeMixin, _Base):
        pass

    return _Manager()


def test_fetch_mode_mixin_get_queryset_true_branch(monkeypatch):
    """Phủ nhánh L15->L16 (Đúng: settings.FETCH_MODE_RAISE là True)."""
    raised_qs = object()
    qs = MagicMock()
    qs.fetch_mode.return_value = raised_qs
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", True)

    assert _make_manager(qs).get_queryset() is raised_qs
    qs.fetch_mode.assert_called_once_with(models.FETCH_RAISE)


def test_fetch_mode_mixin_get_queryset_false_branch(monkeypatch):
    """Phủ nhánh L15->L17 (Sai: settings.FETCH_MODE_RAISE là False)."""
    qs = MagicMock()
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", False)

    assert _make_manager(qs).get_queryset() is qs
    qs.fetch_mode.assert_not_called()
```
