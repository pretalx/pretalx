"""V2-353 (SubmissionContent.object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Kết quả tìm kiếm get_object_or_404(self.get_queryset(), code__iexact=code), self.request.path (khi không tìm thấy đối tượng)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404

from pretalx.orga.views import submission as submission_views

from pretalx.orga.views.submission import SubmissionContent

pytestmark = pytest.mark.unit

def test_V2_353_BB_01_found_object_returned(monkeypatch):
    sub = SimpleNamespace(pk=1, code="ABC123")
    qs = object()
    get_mock = MagicMock(return_value=sub)
    monkeypatch.setattr(submission_views, "get_object_or_404", get_mock)

    view = SubmissionContent()
    view.kwargs = {"code": "ABC123"}
    view.get_queryset = lambda: qs
    view.request = SimpleNamespace(path="/orga/event/e/submissions/ABC123/")

    assert view.object is sub
    get_mock.assert_called_once_with(qs, code__iexact="ABC123")

def test_V2_353_BB_02_http404_on_new_path_with_trailing_slash_returns_none(monkeypatch):
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=Http404("not found")),
    )

    view = SubmissionContent()
    view.kwargs = {}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new/")

    assert view.object is None

def test_V2_353_BB_03_http404_on_new_path_without_trailing_slash_returns_none(monkeypatch):
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=Http404("not found")),
    )

    view = SubmissionContent()
    view.kwargs = {}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new")

    assert view.object is None

def test_V2_353_BB_04_http404_on_non_new_path_returns_exception_object(monkeypatch):
    err = Http404("not found")
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=err),
    )

    view = SubmissionContent()
    view.kwargs = {"code": "NOPE"}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/NOPE/")

    result = view.object
    assert result is err
    assert isinstance(result, Http404)
