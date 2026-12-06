# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-137` (`SubmissionViewSet.get_unversioned_serializer_class`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/submission.py` (dòng 222–227)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-137-WB-01 | `START → 1 → 3 → 5 → EXIT` | L223→L225 (Sai); L225→L227 (Sai) |
| P2 | V2-137-WB-02 | `START → 1 → 2 → EXIT` | L223→L224 (Đúng) |
| P3 | V2-137-WB-03 | `START → 1 → 3 → 4 → EXIT` | L223→L225 (Sai); L225→L226 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-137-WB-01 | P1 | `test_V2_137_C2_branch_L223_false_L225_false` | view = SimpleNamespace(can_change_submissions=False, is_orga=False) | assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionSerializer | L223→L225 (Sai); L225→L227 (Sai) | Pass |
| V2-137-WB-02 | P2 | `test_V2_137_C2_branch_L223_true` | view = SimpleNamespace(can_change_submissions=True, is_orga=False) | assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer | L223→L224 (Đúng) | Pass |
| V2-137-WB-03 | P3 | `test_V2_137_C2_branch_L223_false_L225_true` | view = SimpleNamespace(can_change_submissions=False, is_orga=True) | assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionReviewerSerializer | L223→L225 (Sai); L225→L226 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py
from types import SimpleNamespace

from pretalx.api.serializers.submission import (
    SubmissionOrgaSerializer,
    SubmissionReviewerSerializer,
    SubmissionSerializer,
)
from pretalx.api.views.submission import SubmissionViewSet


def test_V2_137_C2_branch_L223_true():
    """Phủ nhánh L223->L224 (if self.can_change_submissions: Đúng)."""
    view = SimpleNamespace(can_change_submissions=True, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer


def test_V2_137_C2_branch_L223_false_L225_true():
    """Phủ nhánh L223->L225 (Sai) và L225->L226 (if self.is_orga: Đúng)."""
    view = SimpleNamespace(can_change_submissions=False, is_orga=True)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionReviewerSerializer


def test_V2_137_C2_branch_L223_false_L225_false():
    """Phủ nhánh L223->L225 (Sai) và L225->L227 (if self.is_orga: Sai)."""
    view = SimpleNamespace(can_change_submissions=False, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionSerializer
```
