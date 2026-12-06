# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-388` (`ReviewScoreCategory.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/review.py` (dòng 60–65)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_388_ReviewScoreCategory_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-388-WB-01 | `START → 1 → 2 → EXIT` | L62→L65 (Đúng) |
| P2 | V2-388-WB-02 | `START → 1 → EXIT` | L62→thoát hàm (Sai) |
| P3 | V2-388-WB-03 | `START → 1 → EXIT` | L62→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-388-WB-01 | P1 | `test_review_score_category_clean_branches[True-False-1]` | Tham số (is_independent, adding, expected_calls) = (False, False, 0); calls = []; category = ReviewScoreCategory(is_independent=is_independent); category._state.adding = adding (+1 thiết lập) | assert len(calls) == expected_calls; assert calls[0] is category | L62→L65 (Đúng) | Pass |
| V2-388-WB-02 | P2 | `test_review_score_category_clean_branches[False-False-0]` | Tham số (is_independent, adding, expected_calls) = (True, True, 0); calls = []; category = ReviewScoreCategory(is_independent=is_independent); category._state.adding = adding (+1 thiết lập) | assert len(calls) == expected_calls; assert calls[0] is category | L62→thoát hàm (Sai) | Pass |
| V2-388-WB-03 | P3 | `test_review_score_category_clean_branches[True-True-0]` | Tham số (is_independent, adding, expected_calls) = (True, False, 1); calls = []; category = ReviewScoreCategory(is_independent=is_independent); category._state.adding = adding (+1 thiết lập) | assert len(calls) == expected_calls; assert calls[0] is category | L62→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_388_ReviewScoreCategory_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_388_ReviewScoreCategory_clean.py
# U308 (ReviewScoreCategory.clean) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.submission.models import review as review_module
from pretalx.submission.models.review import ReviewScoreCategory


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("is_independent", "adding", "expected_calls"),
    (
        (False, False, 0),
        (True, True, 0),
        (True, False, 1),
    ),
)
def test_review_score_category_clean_branches(
    monkeypatch, is_independent, adding, expected_calls
):
    calls = []
    monkeypatch.setattr(
        review_module,
        "validate_non_independent_category_remains",
        lambda category: calls.append(category),
    )
    category = ReviewScoreCategory(is_independent=is_independent)
    category._state.adding = adding

    category.clean()

    assert len(calls) == expected_calls
    if expected_calls:
        assert calls[0] is category
```
