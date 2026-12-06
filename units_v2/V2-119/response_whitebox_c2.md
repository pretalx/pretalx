# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-119` (`FontSelect.create_option`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 130–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_119_FontSelect_create_option.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-119-WB-01 | `START → 1 → 2 → 3 → 6 → EXIT` | L136→L137 (Đúng); L139→L140 (Đúng) |
| P2 | V2-119-WB-02 | `START → 1 → 2 → 6 → EXIT` | L136→L137 (Đúng); L139→L143 (Sai) |
| P3 | V2-119-WB-03 | `START → 1 → 4 → 5 → 6 → EXIT` | L136→L141 (Sai); L141→L142 (Đúng) |
| P4 | V2-119-WB-04 | `START → 1 → 4 → 6 → EXIT` | L136→L141 (Sai); L141→L143 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-119-WB-01 | P1 | `test_c2_value_in_fonts_with_sample` | widget = FontSelect(fonts={'Inter': {'sample': 'Sample text'}}); option = widget.create_option('font', 'Inter', 'Inter', False, 0) | assert option['attrs']['data-font-family'] == 'Inter'; assert option['attrs']['data-font-sample'] == 'Sample text' | L136→L137 (Đúng); L139→L140 (Đúng) | Pass |
| V2-119-WB-02 | P2 | `test_c2_value_in_fonts_without_sample` | widget = FontSelect(fonts={'Inter': {}}); option = widget.create_option('font', 'Inter', 'Inter', False, 0) | assert option['attrs']['data-font-family'] == 'Inter'; assert 'data-font-sample' not in option['attrs'] | L136→L137 (Đúng); L139→L143 (Sai) | Pass |
| V2-119-WB-03 | P3 | `test_c2_empty_value_with_default_font` | widget = FontSelect(fonts={'Inter': {}}, default_font='Lato'); option = widget.create_option('font', '', 'Default', False, 0) | assert option['attrs']['data-font-family'] == 'Lato' | L136→L141 (Sai); L141→L142 (Đúng) | Pass |
| V2-119-WB-04 | P4 | `test_c2_else_no_default_or_unknown_value` | widget_no_default = FontSelect(fonts={}, default_font=None); widget_unknown = FontSelect(fonts={'Inter': {}}, default_font='Lato') | assert 'data-font-family' not in widget_no_default.create_option('font', '', 'Default', False, 0)['attrs']; assert 'data-font-family' not in widget_unknown.create_option('font', 'Other', 'Other', False, 1)['attrs'] | L136→L141 (Sai); L141→L143 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_119_FontSelect_create_option.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_119_FontSelect_create_option.py
# V2-119 (FontSelect.create_option) — Bộ test Hộp trắng (C2)
import pytest

from pretalx.common.forms.widgets import EnhancedSelect
from pretalx.orga.forms.widgets import FontSelect

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_super(monkeypatch):
    monkeypatch.setattr(
        EnhancedSelect,
        "create_option",
        lambda self, name, value, label, selected, index, subindex=None, attrs=None: {
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": dict(attrs or {}),
        },
    )


def test_c2_value_in_fonts_with_sample(stub_super):
    """Phủ nhánh L136→L137 (Đúng) và L139→L140 (Đúng)."""
    widget = FontSelect(fonts={"Inter": {"sample": "Sample text"}})
    option = widget.create_option("font", "Inter", "Inter", False, 0)
    assert option["attrs"]["data-font-family"] == "Inter"
    assert option["attrs"]["data-font-sample"] == "Sample text"


def test_c2_value_in_fonts_without_sample(stub_super):
    """Phủ nhánh L136→L137 (Đúng) và L139→L143 (Sai)."""
    widget = FontSelect(fonts={"Inter": {}})
    option = widget.create_option("font", "Inter", "Inter", False, 0)
    assert option["attrs"]["data-font-family"] == "Inter"
    assert "data-font-sample" not in option["attrs"]


def test_c2_empty_value_with_default_font(stub_super):
    """Phủ nhánh L136→L141 (Sai) và L141→L142 (Đúng)."""
    widget = FontSelect(fonts={"Inter": {}}, default_font="Lato")
    option = widget.create_option("font", "", "Default", False, 0)
    assert option["attrs"]["data-font-family"] == "Lato"


def test_c2_else_no_default_or_unknown_value(stub_super):
    """Phủ nhánh L136→L141 (Sai) và L141→L143 (Sai)."""
    widget_no_default = FontSelect(fonts={}, default_font=None)
    assert "data-font-family" not in widget_no_default.create_option(
        "font", "", "Default", False, 0
    )["attrs"]

    widget_unknown = FontSelect(fonts={"Inter": {}}, default_font="Lato")
    assert "data-font-family" not in widget_unknown.create_option(
        "font", "Other", "Other", False, 1
    )["attrs"]
```
