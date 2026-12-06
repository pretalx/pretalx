# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-195` (`ReviewCountFilter.filter`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 343–349)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_195_ReviewCountFilter_filter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-195-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L345→L346 (Đúng); L347→L348 (Đúng) |
| P2 | V2-195-WB-02 | `START → 1 → 3 → 5 → EXIT` | L345→L347 (Sai); L347→L349 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-195-WB-01 | P1 | `test_review_count_filter_both_true_branches` | flt = SimpleNamespace(max_count=5); qs = _StubQS(); res = ReviewCountFilter.filter(flt, qs, (1, 4)) | assert res is qs; assert qs.calls == [{'review_count__gte': 1}, {'review_count__lte': 4}] | L345→L346 (Đúng); L347→L348 (Đúng) | Pass |
| V2-195-WB-02 | P2 | `test_review_count_filter_both_false_branches` | flt = SimpleNamespace(max_count=5); qs1 = _StubQS(); qs2 = _StubQS() | assert ReviewCountFilter.filter(flt, qs1, (0, None)) is qs1; assert qs1.calls == []; assert ReviewCountFilter.filter(flt, qs2, (None, 5)) is qs2 (+1 assert) | L345→L347 (Sai); L347→L349 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_195_ReviewCountFilter_filter.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_195_ReviewCountFilter_filter.py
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
```
