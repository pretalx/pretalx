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
