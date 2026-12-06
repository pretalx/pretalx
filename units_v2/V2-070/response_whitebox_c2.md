# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-070` (`PretalxSerializer.get_extra_flex_field`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 139–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_070_PretalxSerializer_get_extra_flex_field.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-070-WB-01 | `START → 1 → 2 → EXIT` | L140→L141 (Đúng) |
| P2 | V2-070-WB-02 | `START → 1 → 3 → 9 → EXIT` | L140→L143 (Sai); L143→L155 (Sai) |
| P3 | V2-070-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 8 → 9 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 7 → 5 → 8 → 9 → EXIT` | L140→L143 (Sai); L143→L144 (Đúng); L149→L150 (lặp); L149→L152 (thoát vòng lặp); L150→L149 (Sai); L150→L151 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-070-WB-01 | P1 | `test_c2_not_in_expand_returns_none` | ser = _make_serializer(config={'expand': ([], {})}) | assert PretalxSerializer.get_extra_flex_field(ser, 'answers') is None | L140→L141 (Đúng) | Pass |
| V2-070-WB-02 | P2 | `test_c2_cached_serializer_returned` | cached_obj = object(); ser = _make_serializer(config={'expand': (['answers'], {})}, cached={'answers': cached_ob… | assert PretalxSerializer.get_extra_flex_field(ser, 'answers') is cached_obj | L140→L143 (Sai); L143→L155 (Sai) | Pass |
| V2-070-WB-03 | P3 | `test_c2_build_serializer_covers_loop_and_both_inner_branches` | ser = _make_serializer(config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['…; res = PretalxSerializer.get_extra_flex_field(ser, 'answers') | assert res.kwargs == {'context': {'c': 1}, 'parent': ser, 'fields': ['id']}; assert ser._extra_flex_field_serializers['answers'] is res | L140→L143 (Sai); L143→L144 (Đúng); L149→L150 (lặp); L149→L152 (thoát vòng lặp); L150→L149 (Sai); L150→L151 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_070_PretalxSerializer_get_extra_flex_field.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_070_PretalxSerializer_get_extra_flex_field.py
# V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _make_serializer(*, config, cached=None):
    return SimpleNamespace(
        extra_flex_field_config=config,
        _extra_flex_field_serializers={} if cached is None else dict(cached),
        Meta=SimpleNamespace(extra_expandable_fields={"answers": ("Lazy", {})}),
        context={"c": 1},
        _get_serializer_class_from_lazy_string=lambda klass: (
            lambda **kw: SimpleNamespace(kwargs=kw)
        ),
    )


def test_c2_not_in_expand_returns_none():
    # L140->L141 (T)
    ser = _make_serializer(config={"expand": ([], {})})
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None


def test_c2_cached_serializer_returned():
    # L140->L143 (F), L143->L155 (F)
    cached_obj = object()
    ser = _make_serializer(
        config={"expand": (["answers"], {})},
        cached={"answers": cached_obj},
    )
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is cached_obj


def test_c2_build_serializer_covers_loop_and_both_inner_branches():
    # L140->L143 (F), L143->L144 (T), L149 loop (3x) + exit, L150 (T & F)
    ser = _make_serializer(
        config={
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
            "omit": ([], {"other": ["x"]}),
        }
    )
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res.kwargs == {"context": {"c": 1}, "parent": ser, "fields": ["id"]}
    assert ser._extra_flex_field_serializers["answers"] is res
```
