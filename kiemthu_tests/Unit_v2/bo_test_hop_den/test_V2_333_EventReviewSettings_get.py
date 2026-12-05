"""V2-333 (EventReviewSettings.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request (trạng thái is_htmx(request)), request (giá trị get_htmx_target(request))
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from pretalx.orga.views import event as event_views

from pretalx.orga.views.event import EventReviewSettings

pytestmark = pytest.mark.unit

def _make_view():
    view = EventReviewSettings()
    view.table = SimpleNamespace(name="review-table")
    return view

def test_v2_333_bb_01_htmx_exact_table_content_target(monkeypatch):
    """V2-333-BB-01: is_htmx=True và target='table-content' -> render partial + HX-Push-Url."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/?page=2")
    rendered = HttpResponse("partial")
    render_mock = MagicMock(return_value=rendered)
    super_mock = MagicMock()

    monkeypatch.setattr(event_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda req: "table-content")
    monkeypatch.setattr(event_views, "render", render_mock)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    res = view.get(request)

    assert res is rendered
    assert res["HX-Push-Url"] == "/orga/event/e/settings/review/?page=2"
    render_mock.assert_called_once_with(
        request, "common/includes/table.html#table-content", {"table": view.table}
    )
    super_mock.assert_not_called()

def test_v2_333_bb_02_htmx_prefix_table_content_target(monkeypatch):
    """V2-333-BB-02: is_htmx=True và target='table-content-scores' -> render partial + HX-Push-Url."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/")
    rendered = HttpResponse("partial")

    monkeypatch.setattr(event_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda req: "table-content-scores")
    monkeypatch.setattr(event_views, "render", MagicMock(return_value=rendered))

    res = view.get(request)

    assert res is rendered
    assert res["HX-Push-Url"] == "/orga/event/e/settings/review/"

def test_v2_333_bb_03_htmx_other_target(monkeypatch):
    """V2-333-BB-03: is_htmx=True nhưng target='sidebar' -> gọi super().get."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/")
    render_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_GET")

    monkeypatch.setattr(event_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda req: "sidebar")
    monkeypatch.setattr(event_views, "render", render_mock)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    res = view.get(request)

    assert res == "SUPER_GET"
    render_mock.assert_not_called()
    super_mock.assert_called_once_with(request)

def test_v2_333_bb_04_non_htmx_request(monkeypatch):
    """V2-333-BB-04: is_htmx=False -> không gọi get_htmx_target/render, gọi super().get."""
    view = _make_view()
    request = SimpleNamespace(get_full_path=lambda: "/orga/event/e/settings/review/")
    target_mock = MagicMock()
    render_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_GET")

    monkeypatch.setattr(event_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(event_views, "get_htmx_target", target_mock)
    monkeypatch.setattr(event_views, "render", render_mock)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    res = view.get(request)

    assert res == "SUPER_GET"
    target_mock.assert_not_called()
    render_mock.assert_not_called()
    super_mock.assert_called_once_with(request)
