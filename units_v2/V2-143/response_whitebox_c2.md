# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-143` (`check_admin_email`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/checks.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_143_check_admin_email.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-143-WB-01 | `START → 1 → 2 → EXIT` | L104→L105 (Đúng) |
| P2 | V2-143-WB-02 | `START → 1 → 3 → 4 → EXIT` | L104→L106 (Sai); L106→L107 (Đúng) |
| P3 | V2-143-WB-03 | `START → 1 → 3 → 5 → EXIT` | L104→L106 (Sai); L106→L115 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-143-WB-01 | P1 | `test_check_admin_email_skips_when_app_configs_given` | settings.ADMINS = [] | assert checks.check_admin_email(app_configs=['pretalx.common']) == [] | L104→L105 (Đúng) | Pass |
| V2-143-WB-02 | P2 | `test_check_admin_email_warns_when_admins_empty` | settings.ADMINS = []; messages = checks.check_admin_email(app_configs=None) | assert len(messages) == 1; assert messages[0].level == INFO; assert messages[0].id == 'pretalx.I002' | L104→L106 (Sai); L106→L107 (Đúng) | Pass |
| V2-143-WB-03 | P3 | `test_check_admin_email_ok_when_admins_configured` | settings.ADMINS = [('Admin', 'admin@example.com')] | assert checks.check_admin_email(app_configs=None) == [] | L104→L106 (Sai); L106→L115 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_143_check_admin_email.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_143_check_admin_email.py
# U266 (check_admin_email) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from pretalx.common import checks


pytestmark = pytest.mark.unit


def test_check_admin_email_skips_when_app_configs_given(settings):
    settings.ADMINS = []

    assert checks.check_admin_email(app_configs=["pretalx.common"]) == []


def test_check_admin_email_warns_when_admins_empty(settings):
    settings.ADMINS = []

    messages = checks.check_admin_email(app_configs=None)

    assert len(messages) == 1
    assert messages[0].level == INFO
    assert messages[0].id == "pretalx.I002"


def test_check_admin_email_ok_when_admins_configured(settings):
    settings.ADMINS = [("Admin", "admin@example.com")]

    assert checks.check_admin_email(app_configs=None) == []
```
