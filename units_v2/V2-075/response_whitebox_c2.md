# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-075` (`GenerateCode.save`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/models/mixins.py` (dòng 358–377)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_075_GenerateCode_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-075-WB-01 | `START → 1 → 2 → EXIT` | L359→L360 (Đúng) |
| P2 | V2-075-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 7 → EXIT` | L359→L363 (Sai); L363→L364 (Đúng) |
| P3 | V2-075-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → EXIT ; START → 1 → 3 → 5 → 6 → 8 → 10 → 5 → 6 → 7 → EXIT` | L359→L363 (Sai); L363→L367 (Sai); L375→L377 (Sai) |
| P4 | V2-075-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → EXIT ; START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT ; START → 1 → 3 → 5 → 6 → 8 → 10 → 5 → 6 → 8 → 9 → EXIT` | L359→L363 (Sai); L363→L367 (Sai); L375→L376 (Đúng); L375→L377 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-075-WB-01 | P1 | `test_V2_075_C2_branch_has_code_true` | obj, calls, reset_log = _make_model(monkeypatch, initial_code='FIXED') | assert obj.save(force_update=True) == 'ok:FIXED'; assert reset_log == []; assert calls == [{'force_update': True}] | L359→L360 (Đúng) | Pass |
| V2-075-WB-02 | P2 | `test_V2_075_C2_branch_no_code_with_update_fields_succeeds` | obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=0) | assert obj.save(update_fields=['slug']) == 'ok:C1'; assert calls[0]['update_fields'] == {'code', 'slug'}; assert reset_log == [None] | L359→L363 (Sai); L363→L364 (Đúng) | Pass |
| V2-075-WB-03 | P3 | `test_V2_075_C2_branch_no_update_fields_retry_then_succeed` | obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=2) | assert obj.save() == 'ok:C3'; assert reset_log == [None, None, None]; assert len(calls) == 3 | L359→L363 (Sai); L363→L367 (Sai); L375→L377 (Sai) | Pass |
| V2-075-WB-04 | P4 | `test_V2_075_C2_branch_retry_exhausted_raises` | obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=3); obj.save() | Ném ngoại lệ (pytest.raises(IntegrityError)); assert len(calls) == 3; assert reset_log == [None, None, None] | L359→L363 (Sai); L363→L367 (Sai); L375→L376 (Đúng); L375→L377 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_075_GenerateCode_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_075_GenerateCode_save.py
from contextlib import nullcontext

import pytest
from django.db import IntegrityError

from pretalx.common.models import mixins
from pretalx.common.models.mixins import GenerateCode


def _make_model(monkeypatch, initial_code=None, fail_times=0):
    monkeypatch.setattr(mixins.transaction, "atomic", lambda: nullcontext())
    calls = []
    reset_log = []

    class FakeBase:
        def save(self, *args, **kwargs):
            calls.append(dict(kwargs))
            if len(calls) <= fail_times:
                raise IntegrityError("collision")
            return f"ok:{self.code}"

    class DummyModel(GenerateCode, FakeBase):
        code_property = "code"

        def __init__(self):
            self.code = initial_code

        def assign_code(self):
            reset_log.append(self.code)
            self.code = f"C{len(reset_log)}"

    return DummyModel(), calls, reset_log


def test_V2_075_C2_branch_has_code_true(monkeypatch):
    # Nhánh L359→L360 (Đúng)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code="FIXED")
    assert obj.save(force_update=True) == "ok:FIXED"
    assert reset_log == []
    assert calls == [{"force_update": True}]


def test_V2_075_C2_branch_no_code_with_update_fields_succeeds(monkeypatch):
    # Nhánh L359→L363 (Sai), L363→L364 (Đúng)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=0)
    assert obj.save(update_fields=["slug"]) == "ok:C1"
    assert calls[0]["update_fields"] == {"code", "slug"}
    assert reset_log == [None]


def test_V2_075_C2_branch_no_update_fields_retry_then_succeed(monkeypatch):
    # Nhánh L359→L363 (Sai), L363→L367 (Sai), L375→L377 (Sai)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=2)
    assert obj.save() == "ok:C3"
    assert reset_log == [None, None, None]
    assert len(calls) == 3


def test_V2_075_C2_branch_retry_exhausted_raises(monkeypatch):
    # Nhánh L375→L376 (Đúng)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=3)
    with pytest.raises(IntegrityError):
        obj.save()
    assert len(calls) == 3
    assert reset_log == [None, None, None]
```
