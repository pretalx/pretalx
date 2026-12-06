# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-257` (`TemplateColumn.value`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 218–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_257_TemplateColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-257-WB-01 | `START → 1 → 2 → EXIT` | L220→L221 (Đúng) |
| P2 | V2-257-WB-02 | `START → 1 → 3 → EXIT` | L220→L222 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-257-WB-01 | P1 | `test_template_column_value_equals_placeholder_branch` | col = TemplateColumn.__new__(TemplateColumn); col.placeholder = 'N/A' | assert col.value(value='x') == '' | L220→L221 (Đúng) | Pass |
| V2-257-WB-02 | P2 | `test_template_column_value_differs_from_placeholder_branch` | col = TemplateColumn.__new__(TemplateColumn); col.placeholder = 'N/A' | assert col.value(value='x') == 'Real' | L220→L222 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_257_TemplateColumn_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_257_TemplateColumn_value.py
# V2-257 (TemplateColumn.value) — Bộ test Hộp trắng (C2)
import pytest
import django_tables2 as tables

from pretalx.common.tables.columns import TemplateColumn

pytestmark = pytest.mark.unit


def test_template_column_value_equals_placeholder_branch(monkeypatch):
    """Phủ nhánh L220->L221 (Đúng: result == self.placeholder)."""
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "N/A")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "N/A"

    assert col.value(value="x") == ""


def test_template_column_value_differs_from_placeholder_branch(monkeypatch):
    """Phủ nhánh L220->L222 (Sai: result != self.placeholder)."""
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "Real")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "N/A"

    assert col.value(value="x") == "Real"
```
