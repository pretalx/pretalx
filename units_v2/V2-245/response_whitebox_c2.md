# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-245` (`HtmlDateTimeInput.format_value`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 547–550)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_245_HtmlDateTimeInput_format_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-245-WB-01 | `START → 1 → 2 → EXIT` | L548→L549 (Đúng) |
| P2 | V2-245-WB-02 | `START → 1 → 3 → EXIT` | L548→L550 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-245-WB-01 | P1 | `test_v2_245_c2_branch_true_datetime` | Gọi `test_v2_245_c2_branch_true_datetime` | assert HtmlDateTimeInput.format_value(SimpleNamespace(), dt.datetime(2026, 3, 4, 9, 8, 7)) == '2026-03-04T09:… | L548→L549 (Đúng) | Pass |
| V2-245-WB-02 | P2 | `test_v2_245_c2_branch_false_falsy_or_non_datetime` | Gọi `test_v2_245_c2_branch_false_falsy_or_non_datetime` | assert HtmlDateTimeInput.format_value(SimpleNamespace(), None) is None; assert HtmlDateTimeInput.format_value(SimpleNamespace(), dt.date(2026, 3, 4)) == dt.date(2026, 3, 4); assert HtmlDateTimeInput.format_value(SimpleN… | L548→L550 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_245_HtmlDateTimeInput_format_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_245_HtmlDateTimeInput_format_value.py
# V2-245 (HtmlDateTimeInput.format_value) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateTimeInput

pytestmark = pytest.mark.unit


def test_v2_245_c2_branch_true_datetime():
    """Phủ nhánh 1: L548→L549 (Đúng: value là dt.datetime)."""
    assert (
        HtmlDateTimeInput.format_value(
            SimpleNamespace(), dt.datetime(2026, 3, 4, 9, 8, 7)
        )
        == "2026-03-04T09:08"
    )


def test_v2_245_c2_branch_false_falsy_or_non_datetime():
    """Phủ nhánh 2: L548→L550 (Sai: value là None, str hoặc dt.date)."""
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), None) is None
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), dt.date(2026, 3, 4)) == dt.date(2026, 3, 4)
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), "2026-03-04T09:08") == "2026-03-04T09:08"
```
