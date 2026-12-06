# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-294` (`validate_event_slug_permitted`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/models/event.py` (dòng 57–86)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_294_validate_event_slug_permitted.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-294-WB-01 | `START → 1 → 2 → EXIT` | L79→L80 (Đúng) |
| P2 | V2-294-WB-02 | `START → 1 → EXIT` | L79→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-294-WB-01 | P1 | `test_V2_294_C2_branch_L79_true_forbidden` | validate_event_slug_permitted('404') | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc_info.value.code == 'invalid' | L79→L80 (Đúng) | Pass |
| V2-294-WB-02 | P2 | `test_V2_294_C2_branch_L79_false_permitted` | Gọi `test_V2_294_C2_branch_L79_false_permitted` | assert validate_event_slug_permitted('conf2026') is None | L79→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_294_validate_event_slug_permitted.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_294_validate_event_slug_permitted.py
"""V2-294 · validate_event_slug_permitted — Bộ test Hộp trắng C2 (100% nhánh)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.models.event import validate_event_slug_permitted


def test_V2_294_C2_branch_L79_true_forbidden():
    """Nhánh C2 #1: L79→L80 (Đúng: value.lower() in forbidden -> raise ValidationError)."""
    with pytest.raises(ValidationError) as exc_info:
        validate_event_slug_permitted("404")
    assert exc_info.value.code == "invalid"


def test_V2_294_C2_branch_L79_false_permitted():
    """Nhánh C2 #2: L79→thoát hàm (Sai: value.lower() not in forbidden -> return None)."""
    assert validate_event_slug_permitted("conf2026") is None
```
