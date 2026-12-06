# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-253` (`drop_sensitive_keys`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/models/mixins.py` (dòng 29–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_253_drop_sensitive_keys.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-253-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → EXIT` | L30→L31 (Đúng); L30→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-253-WB-01 | P1 | `test_drop_sensitive_keys_recursively_strips_sensitive_dict_keys` | payload = {'name': 'Alice', 'password': 'secret', 'nested': {'client_secret': 'xyz', 'api… | assert drop_sensitive_keys(payload) == {'name': 'Alice', 'nested': {'role': 'speaker'}, 'tags': ['a', 'b']} | L30→L31 (Đúng); L30→L36 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_253_drop_sensitive_keys.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_253_drop_sensitive_keys.py
# U232 (drop_sensitive_keys) — Bộ test Hộp trắng (C2)
import uuid
from types import SimpleNamespace
import pytest
from django.db import models
from pretalx.common.models.mixins import LogMixin, drop_sensitive_keys


pytestmark = pytest.mark.unit

class _BaseDeleteModel:
    def __init__(self):
        self.delete_calls = []

    def delete(self, *args, **kwargs):
        self.delete_calls.append((args, kwargs))
        return "deleted"

class _DummyLogModel(LogMixin, _BaseDeleteModel):
    log_prefix = "dummy.item"

    def __init__(self, pk=1, adding=False, log_prefix="dummy.item", log_parent=None):
        super().__init__()
        self.pk = pk
        self._state = SimpleNamespace(adding=adding)
        self.log_prefix = log_prefix
        self.log_parent = log_parent
        self.event = SimpleNamespace(slug="conf")

    def _log_event_kwargs(self):
        return {"event": self.event}


def test_drop_sensitive_keys_recursively_strips_sensitive_dict_keys():
    payload = {
        "name": "Alice",
        "password": "secret",
        "nested": {
            "client_secret": "xyz",
            "api_key_v2": "123",
            "role": "speaker",
        },
        "tags": ["a", "b"],
    }

    assert drop_sensitive_keys(payload) == {
        "name": "Alice",
        "nested": {"role": "speaker"},
        "tags": ["a", "b"],
    }
```
