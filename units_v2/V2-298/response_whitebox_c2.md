# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-298` (`validate_team_has_permission`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/validators/team.py` (dòng 17–19)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_298_validate_team_has_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-298-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → EXIT` | L18→L19 (Đúng); L18→thoát hàm (Sai) |
| P2 | V2-298-WB-02 | `START → 1 → EXIT` | L18→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-298-WB-01 | P1 | `test_V2_298_C2_branch_L18_true_no_permission` | validate_team_has_permission({}) | Ném ngoại lệ (pytest.raises(ValidationError)) | L18→L19 (Đúng); L18→thoát hàm (Sai) | Pass |
| V2-298-WB-02 | P2 | `test_V2_298_C2_branch_L18_false_has_permission` | Gọi `test_V2_298_C2_branch_L18_false_has_permission` | assert validate_team_has_permission({'can_change_submissions': True}) is None | L18→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_298_validate_team_has_permission.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_298_validate_team_has_permission.py
"""V2-298 · validate_team_has_permission — Bộ test Hộp trắng C2 (100% nhánh)."""

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.team import validate_team_has_permission


def test_V2_298_C2_branch_L18_true_no_permission():
    """Nhánh C2 #1: L18→L19 (Đúng: không có quyền nào truthy -> raise ValidationError)."""
    with pytest.raises(ValidationError):
        validate_team_has_permission({})


def test_V2_298_C2_branch_L18_false_has_permission():
    """Nhánh C2 #2: L18→thoát hàm (Sai: có ít nhất 1 quyền truthy -> return None)."""
    assert validate_team_has_permission({"can_change_submissions": True}) is None
```
