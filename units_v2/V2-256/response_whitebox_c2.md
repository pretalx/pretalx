# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-256` (`ColourColumn.value`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 145–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_256_ColourColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-256-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → EXIT` | L146→L147 (Đúng); L146→L148 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-256-WB-01 | P1 | `test_colour_column_value_with_and_without_color_attr` | col = columns.ColourColumn() | assert col.value(_Colored()) == 'Red'; assert col.value('plain') == 'plain' | L146→L147 (Đúng); L146→L148 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_256_ColourColumn_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_256_ColourColumn_value.py
# U332 (ColourColumn.value) — Bộ test Hộp trắng (C2)
import datetime as dt
from decimal import Decimal
from types import SimpleNamespace
import pytest
from django.db.models import F
from django.db.models.functions import Lower
from django.template import Context, Template
from django.utils import timezone as dj_timezone
from pretalx.common.tables import columns
from pretalx.submission.enums import QuestionTarget


pytestmark = pytest.mark.unit

class _BaseColumn:
    def __init__(self, *args, order_by=None, **kwargs):
        self.super_order_by = order_by
        self.super_kwargs = kwargs

class _FunctionOrderColumn(columns.FunctionOrderMixin, _BaseColumn):
    pass


def test_colour_column_value_with_and_without_color_attr():
    class _Colored:
        color = "#ff0000"

        def __str__(self):
            return "Red"

    col = columns.ColourColumn()

    assert col.value(_Colored()) == "Red"
    assert col.value("plain") == "plain"
```
