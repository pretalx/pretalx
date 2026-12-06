# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-100` (`get_option_count_help_text`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/validators/question.py` (dòng 11–28)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_100_get_option_count_help_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-100-WB-01 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |
| P2 | V2-100-WB-02 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |
| P3 | V2-100-WB-03 | `START → 1 → 3 → 4 → 5 → 10 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) |
| P4 | V2-100-WB-04 | `START → 1 → 3 → 4 → 5 → 10 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) |
| P5 | V2-100-WB-05 | `START → 1 → 3 → 4 → 6 → 10 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) |
| P6 | V2-100-WB-06 | `START → 1 → 3 → 7 → 8 → 10 → EXIT` | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) |
| P7 | V2-100-WB-07 | `START → 1 → 3 → 7 → 9 → 10 → EXIT` | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-100-WB-01 | P1 | `test_get_option_count_help_text_branches[Base help-None-None-Base help]` | Tham số (text, min_number, max_number, expected) = ('Base help', None, None, 'Base help'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L13 (Đúng) | Pass |
| V2-100-WB-02 | P2 | `test_get_option_count_help_text_branches[Base help-0-0-Base help]` | Tham số (text, min_number, max_number, expected) = ('Base help', 0, 0, 'Base help'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L13 (Đúng) | Pass |
| V2-100-WB-03 | P3 | `test_get_option_count_help_text_branches[Base help-2-2-Base help Please select exactly 2 options.]` | Tham số (text, min_number, max_number, expected) = ('Base help', 2, 2, 'Base help Please select exactly 2 options.'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) | Pass |
| V2-100-WB-04 | P4 | `test_get_option_count_help_text_branches[-2-2-Please select exactly 2 options.]` | Tham số (text, min_number, max_number, expected) = ('', 2, 2, 'Please select exactly 2 options.'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) | Pass |
| V2-100-WB-05 | P5 | `test_get_option_count_help_text_branches[Base help-1-3-Base help Please select between 1 and 3 options.]` | Tham số (text, min_number, max_number, expected) = ('Base help', 1, 3, 'Base help Please select between 1 and 3 options.'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) | Pass |
| V2-100-WB-06 | P6 | `test_get_option_count_help_text_branches[-2-None-Please select at least 2 options.]` | Tham số (text, min_number, max_number, expected) = ('', 2, None, 'Please select at least 2 options.'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) | Pass |
| V2-100-WB-07 | P7 | `test_get_option_count_help_text_branches[-None-4-Please select at most 4 options.]` | Tham số (text, min_number, max_number, expected) = ('', None, 4, 'Please select at most 4 options.'); Gọi `test_get_option_count_help_text_branches` | assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_100_get_option_count_help_text.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_100_get_option_count_help_text.py
# U147 (get_option_count_help_text) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "min_number", "max_number", "expected"),
    (
        ("Base help", None, None, "Base help"),
        ("Base help", 0, 0, "Base help"),
        ("Base help", 2, 2, "Base help Please select exactly 2 options."),
        ("", 2, 2, "Please select exactly 2 options."),
        ("Base help", 1, 3, "Base help Please select between 1 and 3 options."),
        ("", 2, None, "Please select at least 2 options."),
        ("", None, 4, "Please select at most 4 options."),
    ),
)
def test_get_option_count_help_text_branches(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected
```
