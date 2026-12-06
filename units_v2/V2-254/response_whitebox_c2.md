# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-254` (`LogMixin.delete`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/models/mixins.py` (dòng 181–192)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_254_LogMixin_delete.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-254-WB-01 | `START → 1 → 3 → EXIT` | L184→L192 (Sai) |
| P2 | V2-254-WB-02 | `START → 1 → 3 → EXIT` | L184→L192 (Sai) |
| P3 | V2-254-WB-03 | `START → 1 → 3 → EXIT` | L184→L192 (Sai) |
| P4 | V2-254-WB-04 | `START → 1 → 3 → EXIT` | L184→L192 (Sai) |
| P5 | V2-254-WB-05 | `START → 1 → 2 → 3 → EXIT` | L184→L190 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-254-WB-01 | P1 | `test_delete_skips_parent_logging_when_disabled_or_unconfigured[True-talk.resource-log_parent0]` | Tham số (skip_log, log_prefix, log_parent) = (True, 'talk.resource', SimpleNamespace(log_action=lambda *a, **kw: None)); obj = _DummyLogModel(log_prefix=log_prefix, log_parent=log_parent) | assert obj.delete(skip_log=skip_log) == 'deleted' | L184→L192 (Sai) | Pass |
| V2-254-WB-02 | P2 | `test_delete_skips_parent_logging_when_disabled_or_unconfigured[False-talk.resource-None]` | Tham số (skip_log, log_prefix, log_parent) = (False, 'talk.resource', None); obj = _DummyLogModel(log_prefix=log_prefix, log_parent=log_parent) | assert obj.delete(skip_log=skip_log) == 'deleted' | L184→L192 (Sai) | Pass |
| V2-254-WB-03 | P3 | `test_delete_skips_parent_logging_when_disabled_or_unconfigured[False-talk.resource-log_parent2]` | Tham số (skip_log, log_prefix, log_parent) = (False, 'talk.resource', SimpleNamespace()); obj = _DummyLogModel(log_prefix=log_prefix, log_parent=log_parent) | assert obj.delete(skip_log=skip_log) == 'deleted' | L184→L192 (Sai) | Pass |
| V2-254-WB-04 | P4 | `test_delete_skips_parent_logging_when_disabled_or_unconfigured[False-None-log_parent3]` | Tham số (skip_log, log_prefix, log_parent) = (False, None, SimpleNamespace(log_action=lambda *a, **kw: None)); obj = _DummyLogModel(log_prefix=log_prefix, log_parent=log_parent) | assert obj.delete(skip_log=skip_log) == 'deleted' | L184→L192 (Sai) | Pass |
| V2-254-WB-05 | P5 | `test_delete_logs_on_parent_when_enabled` | parent_calls = []; parent = SimpleNamespace(log_action=lambda action, **kwargs: parent_calls.append((action,…; obj = _DummyLogModel(log_prefix='talk.resource', log_parent=parent) (+1 thiết lập) | assert result == 'deleted'; assert obj.delete_calls == [(('arg1',), {'using': 'default'})]; assert parent_calls == [('talk.resource.delete', {'person': 'bob'})] | L184→L190 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_254_LogMixin_delete.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_254_LogMixin_delete.py
# U185 (LogMixin.delete) — Bộ test Hộp trắng (C2)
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


def test_delete_logs_on_parent_when_enabled():
    parent_calls = []
    parent = SimpleNamespace(
        log_action=lambda action, **kwargs: parent_calls.append((action, kwargs))
    )
    obj = _DummyLogModel(log_prefix="talk.resource", log_parent=parent)

    result = obj.delete("arg1", log_kwargs={"person": "bob"}, using="default")

    assert result == "deleted"
    assert obj.delete_calls == [(("arg1",), {"using": "default"})]
    assert parent_calls == [("talk.resource.delete", {"person": "bob"})]


@pytest.mark.parametrize(
    ("skip_log", "log_prefix", "log_parent"),
    (
        (True, "talk.resource", SimpleNamespace(log_action=lambda *a, **kw: None)),
        (False, "talk.resource", None),
        (False, "talk.resource", SimpleNamespace()),
        (False, None, SimpleNamespace(log_action=lambda *a, **kw: None)),
    ),
)
def test_delete_skips_parent_logging_when_disabled_or_unconfigured(
    skip_log, log_prefix, log_parent
):
    obj = _DummyLogModel(log_prefix=log_prefix, log_parent=log_parent)

    assert obj.delete(skip_log=skip_log) == "deleted"
```
