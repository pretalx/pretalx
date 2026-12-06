# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-104` (`check_celery`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/checks.py` (dòng 30–64)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_104_check_celery.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-104-WB-01 | `START → 1 → 2 → EXIT` | L31→L32 (Đúng) |
| P2 | V2-104-WB-02 | `START → 1 → 3 → 4 → EXIT` | L31→L33 (Sai); L33→L36 (Đúng) |
| P3 | V2-104-WB-03 | `START → 1 → 3 → 5 → 6 → 10 → EXIT` | L31→L33 (Sai); L33→L38 (Sai); L39→L40 (Đúng) |
| P4 | V2-104-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L31→L33 (Sai); L33→L38 (Sai); L39→L49 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-104-WB-01 | P1 | `test_c2_app_configs_truthy` | settings.CELERY_TASK_ALWAYS_EAGER = False; settings.CELERY_RESULT_BACKEND = '' | assert checks.check_celery([object()]) == [] | L31→L32 (Đúng) | Pass |
| V2-104-WB-02 | P2 | `test_c2_always_eager_true` | settings.CELERY_TASK_ALWAYS_EAGER = True; settings.CELERY_RESULT_BACKEND = '' | assert checks.check_celery(None) == [] | L31→L33 (Sai); L33→L36 (Đúng) | Pass |
| V2-104-WB-03 | P3 | `test_c2_no_result_backend` | settings.CELERY_TASK_ALWAYS_EAGER = False; settings.CELERY_RESULT_BACKEND = None; errs = checks.check_celery(None) | assert len(errs) == 1; assert errs[0].level == ERROR; assert errs[0].id == 'pretalx.E001' | L31→L33 (Sai); L33→L38 (Sai); L39→L40 (Đúng) | Pass |
| V2-104-WB-04 | P4 | `test_c2_broker_ok_and_broker_oserror` | settings.CELERY_TASK_ALWAYS_EAGER = False; settings.CELERY_RESULT_BACKEND = 'redis://localhost/0'; ok_conn = SimpleNamespace(channel=lambda: SimpleNamespace(client=SimpleNamespace(llen=lam… (+2 thiết lập) | assert checks.check_celery(None) == []; assert len(warns) == 1; assert warns[0].level == WARNING (+2 assert) | L31→L33 (Sai); L33→L38 (Sai); L39→L49 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_104_check_celery.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_104_check_celery.py
# V2-104 (check_celery) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, WARNING
from pretalx.common import checks


pytestmark = pytest.mark.unit


def test_c2_app_configs_truthy(settings):
    # Phủ L31→L32 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery([object()]) == []


def test_c2_always_eager_true(settings):
    # Phủ L31→L33 (Sai), L33→L36 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = True
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery(None) == []


def test_c2_no_result_backend(settings):
    # Phủ L31→L33 (Sai), L33→L38 (Sai), L39→L40 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = None
    errs = checks.check_celery(None)
    assert len(errs) == 1
    assert errs[0].level == ERROR
    assert errs[0].id == "pretalx.E001"


def test_c2_broker_ok_and_broker_oserror(settings, monkeypatch):
    # Phủ L39→L49 (Sai): nhánh try thành công và nhánh except OSError
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = "redis://localhost/0"

    ok_conn = SimpleNamespace(
        channel=lambda: SimpleNamespace(client=SimpleNamespace(llen=lambda q: 3))
    )
    monkeypatch.setattr(checks.app, "broker_connection", lambda: ok_conn)
    assert checks.check_celery(None) == []

    def fail_llen(q):
        raise OSError("broker down")

    fail_conn = SimpleNamespace(
        channel=lambda: SimpleNamespace(client=SimpleNamespace(llen=fail_llen))
    )
    monkeypatch.setattr(checks.app, "broker_connection", lambda: fail_conn)
    warns = checks.check_celery(None)
    assert len(warns) == 1
    assert warns[0].level == WARNING
    assert warns[0].id == "pretalx.W002"
    assert warns[0].hint == "broker down"
```
