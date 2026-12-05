# U280 (LargeResultSetPaginator.page) — Bộ test Phân hoạch
import pytest
from django.core.paginator import EmptyPage, PageNotAnInteger
from pretalx.common.views.pagination import LargeResultSetPaginator


def test_U280_BB_01():
    page = LargeResultSetPaginator(list(range(50)), 10).page(2)
    assert page.number == 2
    assert list(page.object_list) == list(range(10, 20))
    assert page.has_next() is True


def test_U280_BB_02():
    page = LargeResultSetPaginator(list(range(25)), 10).page(3)
    assert len(page.object_list) == 5
    assert page.has_next() is False
    assert page.end_index() == 25


def test_U280_BB_03():
    page = LargeResultSetPaginator([], 10).page(1)
    assert list(page.object_list) == []
    assert page.has_next() is False
    assert page.start_index() == 0


@pytest.mark.parametrize('number, exc_cls, msg', [(-1, EmptyPage, 'That page number is less than 1'), (10 ** 18, EmptyPage, 'That page contains no results'), (4, EmptyPage, 'That page contains no results')], ids=['U280-BB-04', 'U280-BB-06', 'U280-BB-07'])
def test_paginator_invalid_or_empty_page(number, exc_cls, msg):
    paginator = LargeResultSetPaginator(list(range(25)), 10)
    with pytest.raises(exc_cls, match=msg):
        paginator.page(number)


def test_U280_BB_05():
    paginator = LargeResultSetPaginator(list(range(25)), 10)
    for bad in ("abc", 1.5):
        with pytest.raises(PageNotAnInteger, match="That page number is not an integer"):
            paginator.page(bad)
