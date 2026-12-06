# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-396` (`Submission.signup_places_left`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/submission.py` (dòng 724–728)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_396_Submission_signup_places_left.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-396-WB-01 | `START → 1 → 3 → EXIT` | L726→L728 (Sai) |
| P2 | V2-396-WB-02 | `START → 1 → 2 → EXIT` | L726→L727 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-396-WB-01 | P1 | `test_V2_396_C2_L726_false_capacity_is_int` | sub_available = SimpleNamespace(effective_signup_capacity=5, confirmed_signup_count=2); sub_full = SimpleNamespace(effective_signup_capacity=5, confirmed_signup_count=8) | assert Submission.signup_places_left.func(sub_available) == 3; assert Submission.signup_places_left.func(sub_full) == 0 | L726→L728 (Sai) | Pass |
| V2-396-WB-02 | P2 | `test_V2_396_C2_L726_true_capacity_is_none` | sub = SimpleNamespace(effective_signup_capacity=None, confirmed_signup_count=0) | assert Submission.signup_places_left.func(sub) is None | L726→L727 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_396_Submission_signup_places_left.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_396_Submission_signup_places_left.py
from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def test_V2_396_C2_L726_true_capacity_is_none():
    """Phủ nhánh L726->L727 (Đúng): effective_signup_capacity là None."""
    sub = SimpleNamespace(effective_signup_capacity=None, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) is None


def test_V2_396_C2_L726_false_capacity_is_int():
    """Phủ nhánh L726->L728 (Sai): effective_signup_capacity là số nguyên."""
    sub_available = SimpleNamespace(
        effective_signup_capacity=5, confirmed_signup_count=2
    )
    sub_full = SimpleNamespace(effective_signup_capacity=5, confirmed_signup_count=8)

    assert Submission.signup_places_left.func(sub_available) == 3
    assert Submission.signup_places_left.func(sub_full) == 0
```
