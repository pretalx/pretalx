# V2-195 (ReviewCountFilter.filter) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.submission.interfaces.filters import ReviewCountFilter

pytestmark = pytest.mark.unit


class _StubQS:
    def __init__(self):
        self.calls = []

    def filter(self, **kwargs):
        self.calls.append(kwargs)
        return self


def test_review_count_filter_both_true_branches():
    """Phủ nhánh L345->L346 (Đúng) và L347->L348 (Đúng)."""
    flt = SimpleNamespace(max_count=5)
    qs = _StubQS()

    res = ReviewCountFilter.filter(flt, qs, (1, 4))

    assert res is qs
    assert qs.calls == [{"review_count__gte": 1}, {"review_count__lte": 4}]


def test_review_count_filter_both_false_branches():
    """Phủ nhánh L345->L347 (Sai) và L347->L349 (Sai khi high is None hoặc high >= max_count)."""
    flt = SimpleNamespace(max_count=5)

    qs1 = _StubQS()
    assert ReviewCountFilter.filter(flt, qs1, (0, None)) is qs1
    assert qs1.calls == []

    qs2 = _StubQS()
    assert ReviewCountFilter.filter(flt, qs2, (None, 5)) is qs2
    assert qs2.calls == []
