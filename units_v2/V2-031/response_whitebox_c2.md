# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-031` (`JSONSerializer.format_value`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/export.py` (dòng 169–182)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_031_JSONSerializer_format_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-031-WB-01 | `START → 1 → 2 → EXIT` | L170→L171 (Đúng) |
| P2 | V2-031-WB-02 | `START → 1 → 3 → 4 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → EXIT` | L170→L172 (Sai); L172→L173 (Đúng); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L181 (Đúng) |
| P3 | V2-031-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L175 (Đúng) |
| P4 | V2-031-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L177 (Đúng) |
| P5 | V2-031-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L179 (Đúng) |
| P6 | V2-031-WB-06 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L181 (Đúng) |
| P7 | V2-031-WB-07 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L182 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-031-WB-01 | P1 | `test_c2_L170_true_locale_true_and_false` | val = LazyI18nString({'en': 'Hi'}) | assert _StubSerializer(locale='en').format_value(val) == 'Hi'; assert _StubSerializer(locale=None).format_value(val) is val | L170→L171 (Đúng) | Pass |
| V2-031-WB-02 | P2 | `test_c2_L172_true_collection` | Gọi `test_c2_L172_true_collection` | assert _StubSerializer().format_value([1, 2]) == [1, 2]; assert _StubSerializer().format_value(()) == [] | L170→L172 (Sai); L172→L173 (Đúng); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L181 (Đúng) | Pass |
| V2-031-WB-03 | P3 | `test_c2_L174_true_datetime` | d = dt.datetime(2026, 6, 1, 9, 0, tzinfo=dt.UTC) | assert _StubSerializer().format_value(d) == '2026-06-01T09:00:00+00:00' | L170→L172 (Sai); L172→L174 (Sai); L174→L175 (Đúng) | Pass |
| V2-031-WB-04 | P4 | `test_c2_L176_true_date_and_time` | Gọi `test_c2_L176_true_date_and_time` | assert _StubSerializer().format_value(dt.date(2026, 6, 1)) == '2026-06-01'; assert _StubSerializer().format_value(dt.time(8, 0, 0)) == '08:00:00' | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L177 (Đúng) | Pass |
| V2-031-WB-05 | P5 | `test_c2_L178_true_decimal` | Gọi `test_c2_L178_true_decimal` | assert _StubSerializer().format_value(Decimal('9.99')) == '9.99' | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L179 (Đúng) | Pass |
| V2-031-WB-06 | P6 | `test_c2_L180_true_primitive` | Gọi `test_c2_L180_true_primitive` | assert _StubSerializer().format_value(None) is None; assert _StubSerializer().format_value(False) is False | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L181 (Đúng) | Pass |
| V2-031-WB-07 | P7 | `test_c2_L180_false_other_object` | Gọi `test_c2_L180_false_other_object` | assert _StubSerializer().format_value(object()) | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L182 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_031_JSONSerializer_format_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_031_JSONSerializer_format_value.py
# V2-031 (JSONSerializer.format_value) — Bộ test Hộp trắng (C2)
import datetime as dt
from decimal import Decimal

import pytest
from i18nfield.strings import LazyI18nString

from pretalx.common.tables import export as export_mod
from pretalx.common.tables.export import JSONSerializer

pytestmark = pytest.mark.unit


class _StubSerializer(JSONSerializer):
    def __init__(self, locale=None):
        self.locale = locale


def test_c2_L170_true_locale_true_and_false():
    """Phủ nhánh: L170->L171 (Đúng) với cả self.locale truthy và falsy."""
    val = LazyI18nString({"en": "Hi"})
    assert _StubSerializer(locale="en").format_value(val) == "Hi"
    assert _StubSerializer(locale=None).format_value(val) is val


def test_c2_L172_true_collection():
    """Phủ nhánh: L170->L172 (Sai), L172->L173 (Đúng)."""
    assert _StubSerializer().format_value([1, 2]) == [1, 2]
    assert _StubSerializer().format_value(()) == []


def test_c2_L174_true_datetime(monkeypatch):
    """Phủ nhánh: L172->L174 (Sai), L174->L175 (Đúng)."""
    d = dt.datetime(2026, 6, 1, 9, 0, tzinfo=dt.UTC)
    monkeypatch.setattr(export_mod, "_localize_datetime", lambda x: x)
    assert _StubSerializer().format_value(d) == "2026-06-01T09:00:00+00:00"


def test_c2_L176_true_date_and_time():
    """Phủ nhánh: L174->L176 (Sai), L176->L177 (Đúng)."""
    assert _StubSerializer().format_value(dt.date(2026, 6, 1)) == "2026-06-01"
    assert _StubSerializer().format_value(dt.time(8, 0, 0)) == "08:00:00"


def test_c2_L178_true_decimal():
    """Phủ nhánh: L176->L178 (Sai), L178->L179 (Đúng)."""
    assert _StubSerializer().format_value(Decimal("9.99")) == "9.99"


def test_c2_L180_true_primitive():
    """Phủ nhánh: L178->L180 (Sai), L180->L181 (Đúng)."""
    assert _StubSerializer().format_value(None) is None
    assert _StubSerializer().format_value(False) is False


def test_c2_L180_false_other_object():
    """Phủ nhánh: L180->L182 (Sai)."""
    assert _StubSerializer().format_value(object())
```
