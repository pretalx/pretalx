# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-314` (`OutboxMailTable.value_template_role`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 197–200)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_314_OutboxMailTable_value_template_role.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-314-WB-01 | `START → 1 → 2 → EXIT` | L198→L199 (Đúng) |
| P2 | V2-314-WB-02 | `START → 1 → 3 → EXIT` | L198→L200 (Sai) |
| P3 | V2-314-WB-03 | `START → 1 → 3 → EXIT` | L198→L200 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-314-WB-01 | P1 | `test_V2_314_C2_branch_L198_true_role_present` | record = SimpleNamespace(template=SimpleNamespace(role='accept')) | assert OutboxMailTable.value_template_role(SimpleNamespace(), record) == 'accept' | L198→L199 (Đúng) | Pass |
| V2-314-WB-02 | P2 | `test_V2_314_C2_branch_L198_false_template_none` | record = SimpleNamespace(template=None) | assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None | L198→L200 (Sai) | Pass |
| V2-314-WB-03 | P3 | `test_V2_314_C2_branch_L198_false_role_empty` | record = SimpleNamespace(template=SimpleNamespace(role='')) | assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None | L198→L200 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_314_OutboxMailTable_value_template_role.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_314_OutboxMailTable_value_template_role.py
# V2-314 (OutboxMailTable.value_template_role) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.mail import OutboxMailTable

pytestmark = pytest.mark.unit


def test_V2_314_C2_branch_L198_true_role_present():
    """Phủ nhánh L198->L199 (Đúng): record.template và record.template.role đều truthy."""
    record = SimpleNamespace(template=SimpleNamespace(role="accept"))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) == "accept"


def test_V2_314_C2_branch_L198_false_template_none():
    """Phủ nhánh L198->L200 (Sai): record.template là None."""
    record = SimpleNamespace(template=None)
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None


def test_V2_314_C2_branch_L198_false_role_empty():
    """Phủ nhánh L198->L200 (Sai): record.template có nhưng role rỗng."""
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None
```
