# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-152` (`StaleTolerantGenericForeignKeyDescriptor.__get__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/models/fields.py` (dòng 44–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-152-WB-01 | `START → 1 → 2 → EXIT` | L45→L46 (Đúng) |
| P2 | V2-152-WB-02 | `START → 1 → 3 → 4 → EXIT` | L45→L48 (Sai); L48→L49 (Đúng) |
| P3 | V2-152-WB-03 | `START → 1 → 3 → 5 → EXIT` | L45→L48 (Sai); L48→L54 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-152-WB-01 | P1 | `test_stale_tolerant_gfk_get_returns_none_when_model_is_gone` | descriptor, cached = _make_descriptor(); instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_ONE)); result = descriptor.__get__(instance, SimpleNamespace) | assert result is None; assert cached == [(instance, None)] | L45→L46 (Đúng) | Pass |
| V2-152-WB-02 | P2 | `test_stale_tolerant_gfk_get_restores_fetch_raise_on_exception` | descriptor, _ = _make_descriptor(); instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_RAISE)); descriptor.__get__(instance, SimpleNamespace) | Ném ngoại lệ (pytest.raises(RuntimeError, match='boom')); assert instance._state.fetch_mode is models.FETCH_RAISE | L45→L48 (Sai); L48→L49 (Đúng) | Pass |
| V2-152-WB-03 | P3 | `test_stale_tolerant_gfk_get_delegates_directly_for_non_raise_fetch_mode` | descriptor, _ = _make_descriptor(); instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_ONE)) | assert descriptor.__get__(instance, SimpleNamespace) == 'direct-object'; assert instance._state.fetch_mode is models.FETCH_ONE | L45→L48 (Sai); L48→L54 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py
# U206 (StaleTolerantGenericForeignKeyDescriptor.__get__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.contrib.contenttypes.fields import GenericForeignKeyDescriptor
from django.db import models
from pretalx.common.models.fields import StaleTolerantGenericForeignKeyDescriptor


pytestmark = pytest.mark.unit

def _make_descriptor():
    cached = []
    field = SimpleNamespace(set_cached_value=lambda instance, value: cached.append((instance, value)))
    descriptor = StaleTolerantGenericForeignKeyDescriptor(field)
    return descriptor, cached


def test_stale_tolerant_gfk_get_returns_none_when_model_is_gone(monkeypatch):
    descriptor, cached = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_ONE))
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: True)
    monkeypatch.setattr(
        GenericForeignKeyDescriptor,
        "__get__",
        lambda *args, **kwargs: pytest.fail("super().__get__ should not be called"),
    )

    result = descriptor.__get__(instance, SimpleNamespace)

    assert result is None
    assert cached == [(instance, None)]


def test_stale_tolerant_gfk_get_restores_fetch_raise_on_exception(monkeypatch):
    descriptor, _ = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_RAISE))
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: False)

    def fake_super_get(self, inst, cls=None):
        raise RuntimeError("boom")

    monkeypatch.setattr(GenericForeignKeyDescriptor, "__get__", fake_super_get)

    with pytest.raises(RuntimeError, match="boom"):
        descriptor.__get__(instance, SimpleNamespace)

    assert instance._state.fetch_mode is models.FETCH_RAISE


def test_stale_tolerant_gfk_get_delegates_directly_for_non_raise_fetch_mode(monkeypatch):
    descriptor, _ = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_ONE))
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: False)
    monkeypatch.setattr(
        GenericForeignKeyDescriptor,
        "__get__",
        lambda self, inst, cls=None: "direct-object",
    )

    assert descriptor.__get__(instance, SimpleNamespace) == "direct-object"
    assert instance._state.fetch_mode is models.FETCH_ONE
```
