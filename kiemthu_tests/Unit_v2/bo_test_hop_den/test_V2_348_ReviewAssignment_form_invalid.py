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
