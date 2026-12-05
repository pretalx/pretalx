# V2-195 (ReviewCountFilter.filter) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

from pretalx.submission.interfaces.filters import ReviewCountFilter


class _StubQS:
    def __init__(self):
        self.calls = []

    def filter(self, **kwargs):
        self.calls.append(kwargs)
        return self


def test_V2_195_BB_07():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (0, None))
    assert res is qs
    assert qs.calls == []


def test_V2_195_BB_08():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (1, None))
    assert res is qs
    assert qs.calls == [{"review_count__gte": 1}]


def test_V2_195_BB_09():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 0))
    assert res is qs
    assert qs.calls == [{"review_count__lte": 0}]


def test_V2_195_BB_10():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 9))
    assert res is qs
    assert qs.calls == [{"review_count__lte": 9}]


def test_V2_195_BB_11():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 10))
    assert res is qs
    assert qs.calls == []


def test_V2_195_BB_12():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 11))
    assert res is qs
    assert qs.calls == []
