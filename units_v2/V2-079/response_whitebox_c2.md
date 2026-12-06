# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-079` (`validate_key`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/text/css.py` (dòng 112–130)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_079_validate_key.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 12`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-079-WB-01 | `START → 1 → 2 → EXIT` | L113→L114 (Đúng) |
| P2 | V2-079-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) |
| P3 | V2-079-WB-03 | `START → 1 → 3 → 4 → 5 → 4 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) |
| P4 | V2-079-WB-04 | `START → 1 → 3 → 4 → 5 → 4 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) |
| P5 | V2-079-WB-05 | `START → 1 → 2 → EXIT` | L113→L114 (Đúng) |
| P6 | V2-079-WB-06 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) |
| P7 | V2-079-WB-07 | `START → 1 → 3 → 7 → EXIT` | L113→L115 (Sai); L115→L126 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-079-WB-01 | P1 | `test_validate_key_allows_acceptable_css_property` | Gọi `test_validate_key_allows_acceptable_css_property` | assert validate_key(key='color', style={'color': 'red'}) is None | L113→L114 (Đúng) | Pass |
| V2-079-WB-02 | P2 | `test_validate_key_allows_valid_prefixed_property_values[border-top-1px solid black]` | Tham số (key, value) = ('border-top', '1px solid black'); Gọi `test_validate_key_allows_valid_prefixed_property_values` | assert validate_key(key=key, style={key: value}) is None | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) | Pass |
| V2-079-WB-03 | P3 | `test_validate_key_allows_valid_prefixed_property_values[margin-left-auto]` | Tham số (key, value) = ('margin-left', 'auto'); Gọi `test_validate_key_allows_valid_prefixed_property_values` | assert validate_key(key=key, style={key: value}) is None | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) | Pass |
| V2-079-WB-04 | P4 | `test_validate_key_allows_valid_prefixed_property_values[padding-right-10px]` | Tham số (key, value) = ('padding-right', '10px'); Gọi `test_validate_key_allows_valid_prefixed_property_values` | assert validate_key(key=key, style={key: value}) is None | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) | Pass |
| V2-079-WB-05 | P5 | `test_validate_key_allows_valid_prefixed_property_values[background-color-#ffffff]` | Tham số (key, value) = ('background-color', '#ffffff'); Gọi `test_validate_key_allows_valid_prefixed_property_values` | assert validate_key(key=key, style={key: value}) is None | L113→L114 (Đúng) | Pass |
| V2-079-WB-06 | P6 | `test_validate_key_rejects_disallowed_attribute_in_prefixed_property` | validate_key(key='border-radius', style={'border-radius': 'expression(1)'}) | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'expression(1)' in str(exc_info.value); assert 'border-radius' in str(exc_info.value) | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) | Pass |
| V2-079-WB-07 | P7 | `test_validate_key_rejects_disallowed_css_property` | validate_key(key='position', style={'position': 'fixed'}) | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'position' in str(exc_info.value) | L113→L115 (Sai); L115→L126 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_079_validate_key.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_079_validate_key.py
# U187 (validate_key) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.common.text.css import validate_key


pytestmark = pytest.mark.unit


def test_validate_key_allows_acceptable_css_property():
    assert validate_key(key="color", style={"color": "red"}) is None


@pytest.mark.parametrize(
    ("key", "value"),
    (
        ("border-top", "1px solid black"),
        ("margin-left", "auto"),
        ("padding-right", "10px"),
        ("background-color", "#ffffff"),
    ),
)
def test_validate_key_allows_valid_prefixed_property_values(key, value):
    assert validate_key(key=key, style={key: value}) is None


def test_validate_key_rejects_disallowed_attribute_in_prefixed_property():
    with pytest.raises(ValidationError) as exc_info:
        validate_key(key="border-radius", style={"border-radius": "expression(1)"})

    assert "expression(1)" in str(exc_info.value)
    assert "border-radius" in str(exc_info.value)


def test_validate_key_rejects_disallowed_css_property():
    with pytest.raises(ValidationError) as exc_info:
        validate_key(key="position", style={"position": "fixed"})

    assert "position" in str(exc_info.value)
```
