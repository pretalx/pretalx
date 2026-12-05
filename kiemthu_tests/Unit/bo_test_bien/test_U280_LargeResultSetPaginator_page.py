# U280 (LargeResultSetPaginator.page) — Bộ test Biên
import pytest
from django.core.paginator import EmptyPage, PageNotAnInteger
from pretalx.common.views.pagination import LargeResultSetPaginator


@pytest.mark.parametrize('number, exc_cls, msg', [(922337203685477581, EmptyPage, 'That page contains no results')], ids=['U280-BB-10'])
def test_paginator_invalid_or_empty_page(number, exc_cls, msg):
    paginator = LargeResultSetPaginator(list(range(25)), 10)
    with pytest.raises(exc_cls, match=msg):
        paginator.page(number)


def test_U280_BB_08():
    page = LargeResultSetPaginator(list(range(25)), 10).page(1)
    assert page.number == 1
    assert list(page.object_list) == list(range(10))
    assert page.has_next() is True
    assert page.start_index() == 1
    assert page.end_index() == 10


@pytest.mark.parametrize('total, page_num, expected_len, expected_has_next', [(20, 2, 10, False)], ids=['U280-BB-09'])
def test_paginator_page_boundaries(total, page_num, expected_len, expected_has_next):
    page = LargeResultSetPaginator(list(range(total)), 10).page(page_num)
    assert len(page.object_list) == expected_len
    assert page.has_next() is expected_has_next
