# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-348` (`ReviewAssignment.form_invalid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 924–936)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_348_ReviewAssignment_form_invalid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-348-WB-01 | `START → 1 → 2 → EXIT` | L925→L926 (Đúng) |
| P2 | V2-348-WB-02 | `START → 1 → 3 → EXIT` | L925→L936 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-348-WB-01 | P1 | `test_c2_branch_L925_to_L926_htmx_true` | sentinel = object(); render_mock = MagicMock(return_value=sentinel); super_mock = MagicMock() (+5 thiết lập) | assert result is sentinel; render_mock.assert_called_once_with(view.request, 'orga/review/assignment.html#assignment-field', {'form_fiel…; super_mock.assert_not_called() | L925→L926 (Đúng) | Pass |
| V2-348-WB-02 | P2 | `test_c2_branch_L925_to_L936_htmx_false` | sentinel = object(); super_mock = MagicMock(return_value=sentinel); render_mock = MagicMock() (+5 thiết lập) | assert result is sentinel; super_mock.assert_called_once_with(form); render_mock.assert_not_called() | L925→L936 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_348_ReviewAssignment_form_invalid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_348_ReviewAssignment_form_invalid.py
# V2-348 (ReviewAssignment.form_invalid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.views.generic import FormView

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit


def test_c2_branch_L925_to_L926_htmx_true(monkeypatch):
    """Phủ nhánh L925->L926 (Đúng): is_htmx(self.request) == True -> render partial."""
    sentinel = object()
    render_mock = MagicMock(return_value=sentinel)
    super_mock = MagicMock()
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(review_views, "render", render_mock)
    monkeypatch.setattr(FormView, "form_invalid", super_mock)

    field_obj = object()
    view = ReviewAssignment()
    view.form_type = "submission"
    view.request = SimpleNamespace(POST={"_field": "sub_1"})

    result = view.form_invalid({"sub_1": field_obj})

    assert result is sentinel
    render_mock.assert_called_once_with(
        view.request,
        "orga/review/assignment.html#assignment-field",
        {"form_field": field_obj, "field_code": "sub_1", "direction": "submission"},
    )
    super_mock.assert_not_called()


def test_c2_branch_L925_to_L936_htmx_false(monkeypatch):
    """Phủ nhánh L925->L936 (Sai): is_htmx(self.request) == False -> super().form_invalid(form)."""
    sentinel = object()
    super_mock = MagicMock(return_value=sentinel)
    render_mock = MagicMock()
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(review_views, "render", render_mock)
    monkeypatch.setattr(FormView, "form_invalid", super_mock)

    view = ReviewAssignment()
    view.form_type = "reviewer"
    view.request = SimpleNamespace(POST={})
    form = MagicMock()

    result = view.form_invalid(form)

    assert result is sentinel
    super_mock.assert_called_once_with(form)
    render_mock.assert_not_called()
```
