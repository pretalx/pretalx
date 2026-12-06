# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-400` (`validate_non_independent_category_remains`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/validators/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_400_validate_non_independent_category_remains.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Category | P1: category.event.score_categories còn ít nhất 1 danh mục khác (pk != category.pk) có is_independent=False (exists() == True) → hợp lệ | P2: category.event.score_categories không còn danh mục khác nào có is_independent=False (exists() == False) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-400-BB-01` | Phân hoạch | category: P1 | Sự kiện có 2 danh mục: (pk=1, is_independent=False) và (pk=2, is_independent=False) | validate_non_independent_category_remains(category=cat_1) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-400-BB-02` | Phân hoạch | category: P2 | Sự kiện chỉ có duy nhất danh mục (pk=1, is_independent=False) | validate_non_independent_category_remains(category=cat_1) | ValidationError "You need to keep at least one non-independent score category!" | Đúng như kết quả mong đợi | **Pass** |
| `V2-400-BB-03` | Phân hoạch | category: P2 | Sự kiện có (pk=1, is_independent=False) và danh mục khác (pk=2, is_independent=True) | validate_non_independent_category_remains(category=cat_1) | ValidationError "You need to keep at least one non-independent score category!" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_400_validate_non_independent_category_remains.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_400_validate_non_independent_category_remains.py
"""V2-400 (validate_non_independent_category_remains) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): category
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.core.exceptions import ValidationError

from pretalx.submission.validators.review import (
    validate_non_independent_category_remains,
)

class _FakeCategoryQuerySet:
    def __init__(self, items):
        self._items = list(items)

    def exclude(self, pk=None):
        return _FakeCategoryQuerySet(
            [item for item in self._items if item.pk != pk]
        )

    def filter(self, is_independent=None):
        return _FakeCategoryQuerySet(
            [
                item
                for item in self._items
                if item.is_independent is is_independent
            ]
        )

    def exists(self):
        return bool(self._items)

def _make_category(pk, all_categories):
    event = SimpleNamespace(
        score_categories=_FakeCategoryQuerySet(all_categories)
    )
    return SimpleNamespace(pk=pk, event=event)

def test_V2_400_BB_01_another_non_independent_category_exists():
    categories = [
        SimpleNamespace(pk=1, is_independent=False),
        SimpleNamespace(pk=2, is_independent=False),
    ]
    category = _make_category(pk=1, all_categories=categories)

    assert validate_non_independent_category_remains(category) is None

@pytest.mark.parametrize(
    "categories",
    [
        [SimpleNamespace(pk=1, is_independent=False)],
        [
            SimpleNamespace(pk=1, is_independent=False),
            SimpleNamespace(pk=2, is_independent=True),
        ],
    ],
    ids=["V2-400-BB-02", "V2-400-BB-03"],
)
def test_validate_non_independent_category_remains_invalid(categories):
    category = _make_category(pk=1, all_categories=categories)

    with pytest.raises(ValidationError) as exc_info:
        validate_non_independent_category_remains(category)

    assert exc_info.value.messages == [
        "You need to keep at least one non-independent score category!"
    ]
```
