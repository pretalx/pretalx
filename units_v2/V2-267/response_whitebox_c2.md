# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-267` (`resolve_choices`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 27–30)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_267_resolve_choices.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-267-WB-01 | `START → 1 → 2 → EXIT` | L28→L29 (Đúng) |
| P2 | V2-267-WB-02 | `START → 1 → 3 → EXIT` | L28→L30 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-267-WB-01 | P1 | `test_V2_267_c2_sequence_branch` | choices = {'a': 'Alpha', 'b': 'Beta'} | assert resolve_choices(choices, []) == ''; assert resolve_choices(choices, ['a']) == 'Alpha'; assert resolve_choices(choices, ('a', 'missing', 'b')) == 'Alpha, missing, Beta' | L28→L29 (Đúng) | Pass |
| V2-267-WB-02 | P2 | `test_V2_267_c2_scalar_branch` | choices = {'a': 'Alpha'} | assert resolve_choices(choices, 'a') == 'Alpha'; assert resolve_choices(choices, 'z') == 'z' | L28→L30 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_267_resolve_choices.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_267_resolve_choices.py
# V2-267 (resolve_choices) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.templatetags.history import resolve_choices


pytestmark = pytest.mark.unit


def test_V2_267_c2_sequence_branch():
    choices = {"a": "Alpha", "b": "Beta"}
    assert resolve_choices(choices, []) == ""
    assert resolve_choices(choices, ["a"]) == "Alpha"
    assert resolve_choices(choices, ("a", "missing", "b")) == "Alpha, missing, Beta"


def test_V2_267_c2_scalar_branch():
    choices = {"a": "Alpha"}
    assert resolve_choices(choices, "a") == "Alpha"
    assert resolve_choices(choices, "z") == "z"
```
