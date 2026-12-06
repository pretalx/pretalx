# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-382` (`delete_review`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/review.py` (dòng 24–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_382_delete_review.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-382-WB-01 | `START → 1 → 2 → 4 → EXIT` | L27→L29 (thoát vòng lặp) |
| P2 | V2-382-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L27→L28 (lặp); L27→L29 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-382-WB-01 | P1 | `test_V2_382_C2_L27_loop_zero_times` | entered = _patch_atomic(monkeypatch); review = SimpleNamespace(answers=SimpleNamespace(all=MagicMock(return_value=[])), delete=… | assert delete_review(review, person=None) is None; assert entered == ['enter', 'exit']; review.delete.assert_called_once_with(log_kwargs={'person': None, 'orga': True}) | L27→L29 (thoát vòng lặp) | Pass |
| V2-382-WB-02 | P2 | `test_V2_382_C2_L27_loop_multiple_times` | entered = _patch_atomic(monkeypatch); a1 = SimpleNamespace(delete=MagicMock()); a2 = SimpleNamespace(delete=MagicMock()) (+2 thiết lập) | assert delete_review(review, person=person) is None; assert entered == ['enter', 'exit']; a1.delete.assert_called_once_with(skip_log=True) (+2 assert) | L27→L28 (lặp); L27→L29 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_382_delete_review.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_382_delete_review.py
from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import review as review_mod
from pretalx.submission.domain.review import delete_review


def _patch_atomic(monkeypatch):
    entered = []

    @contextmanager
    def fake_atomic():
        entered.append("enter")
        yield
        entered.append("exit")

    monkeypatch.setattr(review_mod.transaction, "atomic", fake_atomic)
    return entered


def test_V2_382_C2_L27_loop_zero_times(monkeypatch):
    """Phủ nhánh L27->L29 (thoát vòng lặp ngay): review không có câu trả lời."""
    entered = _patch_atomic(monkeypatch)
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[])),
        delete=MagicMock(),
    )

    assert delete_review(review, person=None) is None
    assert entered == ["enter", "exit"]
    review.delete.assert_called_once_with(log_kwargs={"person": None, "orga": True})


def test_V2_382_C2_L27_loop_multiple_times(monkeypatch):
    """Phủ nhánh L27->L28 (lặp) và L27->L29 (thoát vòng lặp): review có 2 câu trả lời."""
    entered = _patch_atomic(monkeypatch)
    a1 = SimpleNamespace(delete=MagicMock())
    a2 = SimpleNamespace(delete=MagicMock())
    person = SimpleNamespace(id=7)
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[a1, a2])),
        delete=MagicMock(),
    )

    assert delete_review(review, person=person) is None
    assert entered == ["enter", "exit"]
    a1.delete.assert_called_once_with(skip_log=True)
    a2.delete.assert_called_once_with(skip_log=True)
    review.delete.assert_called_once_with(log_kwargs={"person": person, "orga": True})
```
