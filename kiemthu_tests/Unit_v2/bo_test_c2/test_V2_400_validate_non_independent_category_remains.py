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
