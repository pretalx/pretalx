# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-348` (`ReviewAssignment.form_invalid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_348_ReviewAssignment_form_invalid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_htmx(self.request) | P1: True (request HTMX) → render partial template; P2: False (request thường) → gọi super().form_invalid(form) | Không có |
| Self.request.POST.get("_field", "") | P1: mã trường tồn tại trong form → truyền form[field_code] vào context | P2: mã trường không tồn tại trong form (hoặc thiếu _field → "" không có trong form) → KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-348-BB-01` | Phân hoạch | is_htmx: P1 (True); _field: P1 | form = {"reviewer_1": bound_field}, self.form_type = "reviewer" | HTMX request với POST={"_field": "reviewer_1"} | Gọi render(request, "orga/review/assignment.html#assignment-field", {"form_field": bound_field, "field_code": "reviewer_1", "direction": "reviewer"}) và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-348-BB-02` | Phân hoạch | is_htmx: P1 (True); _field: P2 (không tồn tại) | form = {"reviewer_1": bound_field} | HTMX request với POST={"_field": "missing"} | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-348-BB-03` | Phân hoạch | is_htmx: P2 (False) | super().form_invalid trả về super_resp | Request thường (không có header HTMX), form bất kỳ | Gọi super().form_invalid(form) và trả về super_resp; không gọi render | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_348_ReviewAssignment_form_invalid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_348_ReviewAssignment_form_invalid.py
"""V2-348 (ReviewAssignment.form_invalid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_htmx(self.request), self.request.POST.get("_field", "")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from django.test import RequestFactory

from django.views.generic import FormView

from pretalx.orga.views import review as review_views

from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit

def test_V2_348_BB_01_htmx_valid_field_renders_partial(monkeypatch):
    render_resp = HttpResponse("partial")
    render_mock = MagicMock(return_value=render_resp)
    super_mock = MagicMock()
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(review_views, "render", render_mock)
    monkeypatch.setattr(FormView, "form_invalid", super_mock)

    bound_field = object()
    view = ReviewAssignment()
    view.form_type = "reviewer"
    view.request = RequestFactory().post("/orga/reviews/assign/", data={"_field": "reviewer_1"})

    result = view.form_invalid({"reviewer_1": bound_field})

    assert result is render_resp
    render_mock.assert_called_once_with(
        view.request,
        "orga/review/assignment.html#assignment-field",
        {
            "form_field": bound_field,
            "field_code": "reviewer_1",
            "direction": "reviewer",
        },
    )
    super_mock.assert_not_called()

def test_V2_348_BB_02_htmx_missing_field_raises_key_error(monkeypatch):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)

    view = ReviewAssignment()
    view.form_type = "reviewer"
    view.request = RequestFactory().post("/orga/reviews/assign/", data={"_field": "missing"})

    with pytest.raises(KeyError):
        view.form_invalid({"reviewer_1": object()})

def test_V2_348_BB_03_non_htmx_delegates_to_super(monkeypatch):
    super_resp = HttpResponse("full-form")
    super_mock = MagicMock(return_value=super_resp)
    render_mock = MagicMock()
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(review_views, "render", render_mock)
    monkeypatch.setattr(FormView, "form_invalid", super_mock)

    view = ReviewAssignment()
    view.form_type = "submission"
    view.request = RequestFactory().post("/orga/reviews/assign/")
    form = {"f": object()}

    result = view.form_invalid(form)

    assert result is super_resp
    super_mock.assert_called_once_with(form)
    render_mock.assert_not_called()
```
