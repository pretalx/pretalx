# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-160` (`filters_to_querydict`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/export.py` (dòng 366–373)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_160_filters_to_querydict.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-160-WB-01 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L368→L369 (lặp); L368→L373 (thoát vòng lặp); L369→L370 (Đúng); L369→L372 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-160-WB-01 | P1 | `test_filters_to_querydict` | empty = export.filters_to_querydict(None); qd = export.filters_to_querydict({'state': ['accepted', 'confirmed'], 'q': 123}) | assert dict(empty) == {}; assert qd.getlist('state') == ['accepted', 'confirmed']; assert qd['q'] == '123' | L368→L369 (lặp); L368→L373 (thoát vòng lặp); L369→L370 (Đúng); L369→L372 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_160_filters_to_querydict.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_160_filters_to_querydict.py
# U207 (filters_to_querydict) — Bộ test Hộp trắng (C2)
import datetime as dt
import io
from decimal import Decimal
from types import SimpleNamespace
import pytest
import xlsxwriter
from django.utils import timezone
from pretalx.common.tables import export


pytestmark = pytest.mark.unit

def _event(tz=dt.timezone.utc):
    return SimpleNamespace(
        locales=["en"],
        named_locales=[("en", "English")],
        locale="en",
        tz=tz,
    )


def test_filters_to_querydict():
    empty = export.filters_to_querydict(None)
    assert dict(empty) == {}

    qd = export.filters_to_querydict({"state": ["accepted", "confirmed"], "q": 123})
    assert qd.getlist("state") == ["accepted", "confirmed"]
    assert qd["q"] == "123"
```
