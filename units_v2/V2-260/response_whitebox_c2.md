# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-260` (`MultiChoiceFilter.get_widget`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/filters.py` (dòng 255–266)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_260_MultiChoiceFilter_get_widget.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-260-WB-01 | `START → 1 → 2 → 4 → EXIT` | L257→L258 (Đúng) |
| P2 | V2-260-WB-02 | `START → 1 → 3 → 4 → EXIT` | L257→L264 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-260-WB-01 | P1 | `test_V2_260_c2_with_counts_true` | fake = SimpleNamespace(with_counts=True, label='Tracks', choices=[SimpleNamespace(value='…; widget = MultiChoiceFilter.get_widget(fake) | assert isinstance(widget, _StubWidget); assert widget.attrs == {'title': 'Tracks', 'data-deferred': 'true'}; assert widget.color_field == 'color_map' (+1 assert) | L257→L258 (Đúng) | Pass |
| V2-260-WB-02 | P2 | `test_V2_260_c2_with_counts_false` | fake = SimpleNamespace(with_counts=False, label=None, choices=[SimpleNamespace(value='1',…; widget = MultiChoiceFilter.get_widget(fake) | assert isinstance(widget, _StubWidget); assert widget.attrs == {'title': '', 'data-deferred': 'true'}; assert widget.color_field is None (+1 assert) | L257→L264 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_260_MultiChoiceFilter_get_widget.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_260_MultiChoiceFilter_get_widget.py
# V2-260 (MultiChoiceFilter.get_widget) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import filters as filters_module
from pretalx.common.tables.filters import MultiChoiceFilter


pytestmark = pytest.mark.unit


class _StubWidget:
    def __init__(self, attrs=None, color_field=None):
        self.attrs = attrs
        self.color_field = color_field
        self.choices = []


def test_V2_260_c2_with_counts_true(monkeypatch):
    monkeypatch.setattr(filters_module, "SelectMultipleWithCount", _StubWidget)
    monkeypatch.setattr(
        filters_module, "CountableOption", lambda label, count: (label, count)
    )
    fake = SimpleNamespace(
        with_counts=True,
        label="Tracks",
        choices=[
            SimpleNamespace(value="1", label="A", count=2),
            SimpleNamespace(value="2", label="B", count=None),
        ],
        _colors=lambda: "color_map",
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, _StubWidget)
    assert widget.attrs == {"title": "Tracks", "data-deferred": "true"}
    assert widget.color_field == "color_map"
    assert widget.choices == [("1", ("A", 2)), ("2", ("B", 0))]


def test_V2_260_c2_with_counts_false(monkeypatch):
    monkeypatch.setattr(filters_module, "EnhancedSelectMultiple", _StubWidget)
    fake = SimpleNamespace(
        with_counts=False,
        label=None,
        choices=[SimpleNamespace(value="1", label="A", count=2)],
        _colors=lambda: None,
    )
    widget = MultiChoiceFilter.get_widget(fake)
    assert isinstance(widget, _StubWidget)
    assert widget.attrs == {"title": "", "data-deferred": "true"}
    assert widget.color_field is None
    assert widget.choices == [("1", "A")]
```
