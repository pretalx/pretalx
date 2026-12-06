# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-222` (`SubmissionTypeViewSet.perform_destroy`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/submission.py` (dòng 569–579)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_222_SubmissionTypeViewSet_perform_destroy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-222-WB-01 | `START → 1 → 2 → EXIT` | L570→L571 (Đúng) |
| P2 | V2-222-WB-02 | `START → 1 → 3 → EXIT` | L570→L574 (Sai) |
| P3 | V2-222-WB-03 | `START → 1 → 3 → 4 → EXIT` | L570→L574 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-222-WB-01 | P1 | `test_v2_222_c2_branch_l570_true_cannot_delete` | view = object.__new__(SubmissionTypeViewSet); view.perform_destroy(SimpleNamespace(pk=1)) | Ném ngoại lệ (pytest.raises(serializers.ValidationError)) | L570→L571 (Đúng) | Pass |
| V2-222-WB-02 | P2 | `test_v2_222_c2_branch_l570_false_super_succeeds` | called = []; view = object.__new__(SubmissionTypeViewSet); inst = SimpleNamespace(pk=2) (+1 thiết lập) | assert called == [inst] | L570→L574 (Sai) | Pass |
| V2-222-WB-03 | P3 | `test_v2_222_c2_branch_l576_except_protected_error` | view = object.__new__(SubmissionTypeViewSet); view.perform_destroy(SimpleNamespace(pk=3)) | Ném ngoại lệ (pytest.raises(serializers.ValidationError)); assert isinstance(exc_info.value.__cause__, ProtectedError) | L570→L574 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_222_SubmissionTypeViewSet_perform_destroy.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_222_SubmissionTypeViewSet_perform_destroy.py
# V2-222 (SubmissionTypeViewSet.perform_destroy) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.db.models.deletion import ProtectedError
from rest_framework import serializers

from pretalx.api.views import submission as submission_views
from pretalx.api.views.submission import PretalxViewSetMixin, SubmissionTypeViewSet

pytestmark = pytest.mark.unit


def test_v2_222_c2_branch_l570_true_cannot_delete(monkeypatch):
    """Nhánh L570->L571 (Đúng): can_delete_submission_type trả về False -> ValidationError."""
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: False
    )
    view = object.__new__(SubmissionTypeViewSet)

    with pytest.raises(serializers.ValidationError):
        view.perform_destroy(SimpleNamespace(pk=1))


def test_v2_222_c2_branch_l570_false_super_succeeds(monkeypatch):
    """Nhánh L570->L574 (Sai): can_delete_submission_type=True và super().perform_destroy thành công."""
    called = []
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: True
    )
    monkeypatch.setattr(
        PretalxViewSetMixin,
        "perform_destroy",
        lambda self, instance: called.append(instance),
    )
    view = object.__new__(SubmissionTypeViewSet)
    inst = SimpleNamespace(pk=2)

    view.perform_destroy(inst)

    assert called == [inst]


def test_v2_222_c2_branch_l576_except_protected_error(monkeypatch):
    """Nhánh except ProtectedError (L576->L577): chuyển ProtectedError thành ValidationError."""
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: True
    )

    def raise_protected(self, instance):
        raise ProtectedError("in use", set())

    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", raise_protected)
    view = object.__new__(SubmissionTypeViewSet)

    with pytest.raises(serializers.ValidationError) as exc_info:
        view.perform_destroy(SimpleNamespace(pk=3))

    assert isinstance(exc_info.value.__cause__, ProtectedError)
```
