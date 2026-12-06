# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-213` (`ReviewSerializer.to_representation`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/review.py` (dòng 163–167)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_213_ReviewSerializer_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-213-WB-01 | `START → 1 → 2 → 3 → EXIT` | L165→L166 (Đúng) |
| P2 | V2-213-WB-02 | `START → 1 → 3 → EXIT` | L165→L167 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-213-WB-01 | P1 | `test_V2_213_C2_branch_L165_true_hides_user` | super_mock = MagicMock(return_value={'id': 1, 'user': 'bob'}); serializer = ReviewSerializer.__new__(ReviewSerializer); serializer._hide_reviewer_identity = True (+2 thiết lập) | assert result == {'id': 1}; assert 'user' not in result; super_mock.assert_called_once_with(instance) | L165→L166 (Đúng) | Pass |
| V2-213-WB-02 | P2 | `test_V2_213_C2_branch_L165_false_keeps_user` | super_mock = MagicMock(return_value={'id': 2, 'user': 'bob'}); serializer = ReviewSerializer.__new__(ReviewSerializer); serializer._hide_reviewer_identity = False (+2 thiết lập) | assert result == {'id': 2, 'user': 'bob'}; super_mock.assert_called_once_with(instance) | L165→L167 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_213_ReviewSerializer_to_representation.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_213_ReviewSerializer_to_representation.py
# V2-213 (ReviewSerializer.to_representation) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer

pytestmark = pytest.mark.unit


def test_V2_213_C2_branch_L165_true_hides_user(monkeypatch):
    super_mock = MagicMock(return_value={"id": 1, "user": "bob"})
    monkeypatch.setattr(ReviewWriteSerializer, "to_representation", super_mock)

    serializer = ReviewSerializer.__new__(ReviewSerializer)
    serializer._hide_reviewer_identity = True
    instance = SimpleNamespace(pk=1)

    result = serializer.to_representation(instance)

    assert result == {"id": 1}
    assert "user" not in result
    super_mock.assert_called_once_with(instance)


def test_V2_213_C2_branch_L165_false_keeps_user(monkeypatch):
    super_mock = MagicMock(return_value={"id": 2, "user": "bob"})
    monkeypatch.setattr(ReviewWriteSerializer, "to_representation", super_mock)

    serializer = ReviewSerializer.__new__(ReviewSerializer)
    serializer._hide_reviewer_identity = False
    instance = SimpleNamespace(pk=2)

    result = serializer.to_representation(instance)

    assert result == {"id": 2, "user": "bob"}
    super_mock.assert_called_once_with(instance)
```
