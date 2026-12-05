"""V2-195 (ReviewCountFilter.filter) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value (unpack low/high), low (phần tử 1 của value), high (phần tử 2 của value so với self.max_count), `value` (unpack `low, high`), `low` (phần tử 1 của `value`), `high` (phần tử 2 của `value`, so với `self.max_count`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.submission.interfaces.filters import ReviewCountFilter

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
