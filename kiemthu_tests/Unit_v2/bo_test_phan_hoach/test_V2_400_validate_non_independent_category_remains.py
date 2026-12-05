"""V2-400 (validate_non_independent_category_remains) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: category (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-400 (validate_non_independent_category_remains) — Bộ test Phân hoạch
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
