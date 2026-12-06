# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-184` (`filter_by_accepted_role`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/domain/queries/profile.py` (dòng 155–164)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_184_filter_by_accepted_role.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-184-WB-01 | `START → 1 → 2 → EXIT` | L160→L161 (Đúng) |
| P2 | V2-184-WB-02 | `START → 1 → 3 → 4 → EXIT` | L160→L162 (Sai); L162→L163 (Đúng) |
| P3 | V2-184-WB-03 | `START → 1 → 3 → 5 → EXIT` | L160→L162 (Sai); L162→L164 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-184-WB-01 | P1 | `test_V2_184_C2_01_speaker_true_branch` | qs = MagicMock(); filtered = object(); qs.filter.return_value = filtered (+1 thiết lập) | assert result is filtered; qs.filter.assert_called_once_with(accepted_submission_count__gt=0) | L160→L161 (Đúng) | Pass |
| V2-184-WB-02 | P2 | `test_V2_184_C2_02_submitter_true_branch` | qs = MagicMock(); filtered = object(); qs.filter.return_value = filtered (+1 thiết lập) | assert result is filtered; qs.filter.assert_called_once_with(accepted_submission_count=0) | L160→L162 (Sai); L162→L163 (Đúng) | Pass |
| V2-184-WB-03 | P3 | `test_V2_184_C2_03_other_role_false_branch` | qs = MagicMock(); result = filter_by_accepted_role(qs, 'all') | assert result is qs; qs.filter.assert_not_called() | L160→L162 (Sai); L162→L164 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_184_filter_by_accepted_role.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_184_filter_by_accepted_role.py
from unittest.mock import MagicMock

from pretalx.person.domain.queries.profile import filter_by_accepted_role


def test_V2_184_C2_01_speaker_true_branch():
    """Phủ nhánh L160→L161 (True)."""
    qs = MagicMock()
    filtered = object()
    qs.filter.return_value = filtered

    result = filter_by_accepted_role(qs, "speaker")

    assert result is filtered
    qs.filter.assert_called_once_with(accepted_submission_count__gt=0)


def test_V2_184_C2_02_submitter_true_branch():
    """Phủ nhánh L160→L162 (False), L162→L163 (True)."""
    qs = MagicMock()
    filtered = object()
    qs.filter.return_value = filtered

    result = filter_by_accepted_role(qs, "submitter")

    assert result is filtered
    qs.filter.assert_called_once_with(accepted_submission_count=0)


def test_V2_184_C2_03_other_role_false_branch():
    """Phủ nhánh L160→L162 (False), L162→L164 (False)."""
    qs = MagicMock()

    result = filter_by_accepted_role(qs, "all")

    assert result is qs
    qs.filter.assert_not_called()
```
