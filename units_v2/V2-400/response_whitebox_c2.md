# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-400` (`validate_non_independent_category_remains`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/validators/review.py` (dòng 18–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_400_validate_non_independent_category_remains.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-400-WB-01 | `START → 1 → 2 → EXIT` | L19→L24 (Đúng) |
| P2 | V2-400-WB-02 | `START → 1 → EXIT` | L19→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-400-WB-01 | P1 | `test_c2_branch_L19_to_L24_true_raises_validation_error` | category, score_categories, excluded_qs, filtered_qs = _make_mock_category(pk=5, exists_r…; validate_non_independent_category_remains(category) | Ném ngoại lệ (pytest.raises(ValidationError)); score_categories.exclude.assert_called_once_with(pk=5); excluded_qs.filter.assert_called_once_with(is_independent=False) (+2 assert) | L19→L24 (Đúng) | Pass |
| V2-400-WB-02 | P2 | `test_c2_branch_L19_to_exit_false_returns_none` | category, score_categories, excluded_qs, filtered_qs = _make_mock_category(pk=5, exists_r… | assert validate_non_independent_category_remains(category) is None; score_categories.exclude.assert_called_once_with(pk=5); excluded_qs.filter.assert_called_once_with(is_independent=False) (+1 assert) | L19→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_400_validate_non_independent_category_remains.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_400_validate_non_independent_category_remains.py
# V2-400 (validate_non_independent_category_remains) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.validators.review import (
    validate_non_independent_category_remains,
)


def _make_mock_category(pk, exists_result):
    filtered_qs = MagicMock()
    filtered_qs.exists.return_value = exists_result
    excluded_qs = MagicMock()
    excluded_qs.filter.return_value = filtered_qs
    score_categories = MagicMock()
    score_categories.exclude.return_value = excluded_qs
    event = SimpleNamespace(score_categories=score_categories)
    return SimpleNamespace(pk=pk, event=event), score_categories, excluded_qs, filtered_qs


def test_c2_branch_L19_to_L24_true_raises_validation_error():
    """Phủ nhánh L19→L24 (Đúng): không còn danh mục không độc lập khác (exists() == False)."""
    category, score_categories, excluded_qs, filtered_qs = _make_mock_category(
        pk=5, exists_result=False
    )

    with pytest.raises(ValidationError) as exc_info:
        validate_non_independent_category_remains(category)

    score_categories.exclude.assert_called_once_with(pk=5)
    excluded_qs.filter.assert_called_once_with(is_independent=False)
    filtered_qs.exists.assert_called_once_with()
    assert exc_info.value.messages == [
        "You need to keep at least one non-independent score category!"
    ]


def test_c2_branch_L19_to_exit_false_returns_none():
    """Phủ nhánh L19→thoát hàm (Sai): còn ít nhất 1 danh mục không độc lập khác (exists() == True)."""
    category, score_categories, excluded_qs, filtered_qs = _make_mock_category(
        pk=5, exists_result=True
    )

    assert validate_non_independent_category_remains(category) is None
    score_categories.exclude.assert_called_once_with(pk=5)
    excluded_qs.filter.assert_called_once_with(is_independent=False)
    filtered_qs.exists.assert_called_once_with()
```
