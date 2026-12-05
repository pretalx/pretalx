# U280 (LargeResultSetPaginator.page) — Bộ test Cận biên
import pytest
from django.core.paginator import EmptyPage, PageNotAnInteger
from pretalx.common.views.pagination import LargeResultSetPaginator


@pytest.mark.parametrize('number, exc_cls, msg', [(0, EmptyPage, 'That page number is less than 1'), (922337203685477580, EmptyPage, 'That page contains no results'), (922337203685477582, EmptyPage, 'That page contains no results')], ids=['U280-BB-11', 'U280-BB-15', 'U280-BB-16'])
def test_paginator_invalid_or_empty_page(number, exc_cls, msg):
    paginator = LargeResultSetPaginator(list(range(25)), 10)
    with pytest.raises(exc_cls, match=msg):
        paginator.page(number)


@pytest.mark.parametrize('total, page_num, expected_len, expected_has_next', [(25, 2, 10, True), (21, 2, 10, True), (19, 2, 9, False)], ids=['U280-BB-12', 'U280-BB-13', 'U280-BB-14'])
def test_paginator_page_boundaries(total, page_num, expected_len, expected_has_next):
    page = LargeResultSetPaginator(list(range(total)), 10).page(page_num)
    assert len(page.object_list) == expected_len
    assert page.has_next() is expected_has_next
