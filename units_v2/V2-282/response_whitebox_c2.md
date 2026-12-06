# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-282` (`has_event_access_perm`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/mixins.py` (dòng 153–157)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_282_has_event_access_perm.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-282-WB-01 | `START → 1 → 2 → EXIT` | L154→L155 (Đúng) |
| P2 | V2-282-WB-02 | `START → 1 → 3 → EXIT` | L154→L156 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-282-WB-01 | P1 | `test_c2_branch_request_user_has_perm_true` | get_user = MagicMock(); req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: True)) | assert has_event_access_perm(req, 'perm', 'obj') is True; get_user.assert_not_called() | L154→L155 (Đúng) | Pass |
| V2-282-WB-02 | P2 | `test_c2_branch_request_user_has_perm_false_fallback_cases` | req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: False)) | assert has_event_access_perm(req, 'perm', 'obj') is False; assert has_event_access_perm(req, 'perm', 'obj') is True | L154→L156 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_282_has_event_access_perm.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_282_has_event_access_perm.py
# V2-282 (has_event_access_perm) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.common.views.mixins as mixins_mod
from pretalx.common.views.mixins import has_event_access_perm

pytestmark = pytest.mark.unit


def test_c2_branch_request_user_has_perm_true(monkeypatch):
    # Phủ nhánh L154→L155 (Đúng)
    get_user = MagicMock()
    monkeypatch.setattr(mixins_mod, "get_event_access_user", get_user)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: True))

    assert has_event_access_perm(req, "perm", "obj") is True
    get_user.assert_not_called()


def test_c2_branch_request_user_has_perm_false_fallback_cases(monkeypatch):
    # Phủ nhánh L154→L156 (Sai) với cả 3 tình huống biểu thức logic dòng 157
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: False))

    monkeypatch.setattr(mixins_mod, "get_event_access_user", lambda r: None)
    assert has_event_access_perm(req, "perm", "obj") is False

    monkeypatch.setattr(
        mixins_mod,
        "get_event_access_user",
        lambda r: SimpleNamespace(has_perm=lambda p, o: False),
    )
    assert has_event_access_perm(req, "perm", "obj") is False

    monkeypatch.setattr(
        mixins_mod,
        "get_event_access_user",
        lambda r: SimpleNamespace(has_perm=lambda p, o: True),
    )
    assert has_event_access_perm(req, "perm", "obj") is True
```
