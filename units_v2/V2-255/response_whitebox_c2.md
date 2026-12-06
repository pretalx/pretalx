# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-255` (`ColourColumn.render`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 138–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_255_ColourColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-255-WB-01 | `START → 1 → 2 → 4 → EXIT` | L139→L140 (Đúng) |
| P2 | V2-255-WB-02 | `START → 1 → 3 → 4 → EXIT` | L139→L142 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-255-WB-01 | P1 | `test_colour_column_render_value_has_color_branch` | dot_mock = MagicMock(return_value='DOT1'); col = ColourColumn.__new__(ColourColumn) | assert col.render(_Colored(), SimpleNamespace(color='#999999')) == 'DOT1'; dot_mock.assert_called_once_with(color='#123456', label='Label') | L139→L140 (Đúng) | Pass |
| V2-255-WB-02 | P2 | `test_colour_column_render_fallback_record_color_branch` | dot_mock = MagicMock(return_value='DOT2'); col = ColourColumn.__new__(ColourColumn) | assert col.render('Plain', SimpleNamespace(color='#abcdef')) == 'DOT2'; dot_mock.assert_called_once_with(color='#abcdef', label='Plain') | L139→L142 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_255_ColourColumn_render.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_255_ColourColumn_render.py
# V2-255 (ColourColumn.render) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.common.tables import columns
from pretalx.common.tables.columns import ColourColumn

pytestmark = pytest.mark.unit


class _Colored:
    color = "#123456"

    def __str__(self):
        return "Label"


def test_colour_column_render_value_has_color_branch(monkeypatch):
    """Phủ nhánh L139->L140 (Đúng: hasattr(value, 'color'))."""
    dot_mock = MagicMock(return_value="DOT1")
    monkeypatch.setattr(columns, "color_dot", dot_mock)
    col = ColourColumn.__new__(ColourColumn)

    assert col.render(_Colored(), SimpleNamespace(color="#999999")) == "DOT1"
    dot_mock.assert_called_once_with(color="#123456", label="Label")


def test_colour_column_render_fallback_record_color_branch(monkeypatch):
    """Phủ nhánh L139->L142 (Sai: value không có thuộc tính 'color')."""
    dot_mock = MagicMock(return_value="DOT2")
    monkeypatch.setattr(columns, "color_dot", dot_mock)
    col = ColourColumn.__new__(ColourColumn)

    assert col.render("Plain", SimpleNamespace(color="#abcdef")) == "DOT2"
    dot_mock.assert_called_once_with(color="#abcdef", label="Plain")
```
