import pytest
from django.core.paginator import EmptyPage

from pretalx.common.views.pagination import LargeResultSetPaginator

pytestmark = pytest.mark.unit


def test_large_result_set_paginator_page_returns_items_and_has_next():
    paginator = LargeResultSetPaginator(["a", "b", "c"], per_page=2)

    page1 = paginator.page(1)
    assert list(page1.object_list) == ["a", "b"]
    assert page1.has_next() is True

    page2 = paginator.page(2)
    assert list(page2.object_list) == ["c"]
    assert page2.has_next() is False


def test_large_result_set_paginator_page_empty_first_page_allowed():
    paginator = LargeResultSetPaginator([], per_page=2)

    page1 = paginator.page(1)

    assert list(page1.object_list) == []
    assert page1.has_next() is False


def test_large_result_set_paginator_page_empty_later_page_raises_empty_page():
    paginator = LargeResultSetPaginator(["a", "b"], per_page=2)

    with pytest.raises(EmptyPage):
        paginator.page(2)
