# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-398` (`can_view_reviews`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/rules.py` (dòng 133–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_398_can_view_reviews.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-398-WB-01 | `START → 1 → 2 → EXIT` | L134→L135 (Đúng) |
| P2 | V2-398-WB-02 | `START → 1 → 3 → EXIT` | L134→L136 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-398-WB-01 | P1 | `test_V2_398_C2_L134_true_can_view_all_reviews` | Gọi `test_V2_398_C2_L134_true_can_view_all_reviews` | assert can_view_reviews(SimpleNamespace(pk=1), SimpleNamespace()) is True | L134→L135 (Đúng) | Pass |
| V2-398-WB-02 | P2 | `test_V2_398_C2_L134_false_after_review_checks` | user = SimpleNamespace(pk=1); phase_ok = SimpleNamespace(can_see_other_reviews='after_review'); phase_no = SimpleNamespace(can_see_other_reviews='never') | assert can_view_reviews(user, _make_submission(None, has_review=True)) is False; assert can_view_reviews(user, _make_submission(phase_no, has_review=True)) is False; assert can_view_reviews(user, _make_submission(phase_… | L134→L136 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_398_can_view_reviews.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_398_can_view_reviews.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission import rules as rules_mod
from pretalx.submission.rules import can_view_reviews


def _make_submission(phase, has_review=False):
    reviews_qs = SimpleNamespace(exists=MagicMock(return_value=has_review))
    reviews = SimpleNamespace(filter=MagicMock(return_value=reviews_qs))
    return SimpleNamespace(
        event=SimpleNamespace(active_review_phase=phase),
        reviews=reviews,
    )


def test_V2_398_C2_L134_true_can_view_all_reviews(monkeypatch):
    """Phủ nhánh L134->L135 (Đúng): can_view_all_reviews(user, obj) trả về True."""
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: True)
    assert can_view_reviews(SimpleNamespace(pk=1), SimpleNamespace()) is True


def test_V2_398_C2_L134_false_after_review_checks(monkeypatch):
    """Phủ nhánh L134->L136 (Sai): kiểm tra phase và submission.reviews.filter(...).exists()."""
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase_ok = SimpleNamespace(can_see_other_reviews="after_review")
    phase_no = SimpleNamespace(can_see_other_reviews="never")

    assert can_view_reviews(user, _make_submission(None, has_review=True)) is False
    assert can_view_reviews(user, _make_submission(phase_no, has_review=True)) is False
    assert can_view_reviews(user, _make_submission(phase_ok, has_review=False)) is False
    assert can_view_reviews(user, _make_submission(phase_ok, has_review=True)) is True
```
