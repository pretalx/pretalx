# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-219` (`ReviewViewSet.get_unversioned_serializer_class`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/review.py` (dòng 96–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-219-WB-01 | `START → 1 → 2 → EXIT` | L97→L98 (Đúng) |
| P2 | V2-219-WB-02 | `START → 1 → 3 → EXIT` | L97→L99 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-219-WB-01 | P1 | `test_V2_219_C2_branch_L97_true_unsafe_method_returns_write_serializer` | view = SimpleNamespace(request=SimpleNamespace(method='POST')); cls = ReviewViewSet.get_unversioned_serializer_class(view) | assert cls is ReviewWriteSerializer | L97→L98 (Đúng) | Pass |
| V2-219-WB-02 | P2 | `test_V2_219_C2_branch_L97_false_safe_method_returns_read_serializer` | view = SimpleNamespace(request=SimpleNamespace(method='GET')); cls = ReviewViewSet.get_unversioned_serializer_class(view) | assert cls is ReviewSerializer | L97→L99 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py
# V2-219 (ReviewViewSet.get_unversioned_serializer_class) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer
from pretalx.api.views.review import ReviewViewSet

pytestmark = pytest.mark.unit


def test_V2_219_C2_branch_L97_true_unsafe_method_returns_write_serializer():
    view = SimpleNamespace(request=SimpleNamespace(method="POST"))

    cls = ReviewViewSet.get_unversioned_serializer_class(view)

    assert cls is ReviewWriteSerializer


def test_V2_219_C2_branch_L97_false_safe_method_returns_read_serializer():
    view = SimpleNamespace(request=SimpleNamespace(method="GET"))

    cls = ReviewViewSet.get_unversioned_serializer_class(view)

    assert cls is ReviewSerializer
```
