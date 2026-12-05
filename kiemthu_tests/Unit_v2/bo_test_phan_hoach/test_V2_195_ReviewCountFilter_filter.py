# V2-195 (ReviewCountFilter.filter) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.submission.interfaces.filters import ReviewCountFilter


class _StubQS:
    def __init__(self):
        self.calls = []

    def filter(self, **kwargs):
        self.calls.append(kwargs)
        return self


def test_V2_195_BB_01():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (2, 7))
    assert res is qs
    assert qs.calls == [{"review_count__gte": 2}, {"review_count__lte": 7}]


def test_V2_195_BB_02():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (3, None))
    assert res is qs
    assert qs.calls == [{"review_count__gte": 3}]


def test_V2_195_BB_03():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 5))
    assert res is qs
    assert qs.calls == [{"review_count__lte": 5}]


def test_V2_195_BB_04():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (0, 15))
    assert res is qs
    assert qs.calls == []


def test_V2_195_BB_05():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    with pytest.raises(TypeError):
        ReviewCountFilter.filter(flt, qs, None)


def test_V2_195_BB_06():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    with pytest.raises(ValueError):
        ReviewCountFilter.filter(flt, qs, (1,))
