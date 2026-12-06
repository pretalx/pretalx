# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-279` (`OrgaCRUDView.get_generic_permission_object`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 817–820)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_279_OrgaCRUDView_get_generic_permission_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-279-WB-01 | `START → 1 → 3 → EXIT` | L818→L820 (Sai) |
| P2 | V2-279-WB-02 | `START → 1 → 3 → EXIT` | L818→L820 (Sai) |
| P3 | V2-279-WB-03 | `START → 1 → 2 → EXIT` | L818→L819 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-279-WB-01 | P1 | `test_c2_branch_event_false_with_organiser` | organiser = SimpleNamespace(slug='org'); view = SimpleNamespace(event=None, request=SimpleNamespace(organiser=organiser)) | assert OrgaCRUDView.get_generic_permission_object(view) is organiser | L818→L820 (Sai) | Pass |
| V2-279-WB-02 | P2 | `test_c2_branch_event_false_without_organiser` | view = SimpleNamespace(event=None, request=SimpleNamespace()) | assert OrgaCRUDView.get_generic_permission_object(view) is None | L818→L820 (Sai) | Pass |
| V2-279-WB-03 | P3 | `test_c2_branch_event_true` | event = SimpleNamespace(slug='demo'); view = SimpleNamespace(event=event, request=SimpleNamespace()) | assert OrgaCRUDView.get_generic_permission_object(view) is event | L818→L819 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_279_OrgaCRUDView_get_generic_permission_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_279_OrgaCRUDView_get_generic_permission_object.py
# V2-279 (OrgaCRUDView.get_generic_permission_object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from pretalx.common.views.generic import OrgaCRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_event_true():
    # Phủ nhánh L818→L819 (Đúng)
    event = SimpleNamespace(slug="demo")
    view = SimpleNamespace(event=event, request=SimpleNamespace())

    assert OrgaCRUDView.get_generic_permission_object(view) is event


def test_c2_branch_event_false_with_organiser():
    # Phủ nhánh L818→L820 (Sai) khi request có organiser
    organiser = SimpleNamespace(slug="org")
    view = SimpleNamespace(event=None, request=SimpleNamespace(organiser=organiser))

    assert OrgaCRUDView.get_generic_permission_object(view) is organiser


def test_c2_branch_event_false_without_organiser():
    # Phủ nhánh L818→L820 (Sai) khi request không có organiser
    view = SimpleNamespace(event=None, request=SimpleNamespace())

    assert OrgaCRUDView.get_generic_permission_object(view) is None
```
