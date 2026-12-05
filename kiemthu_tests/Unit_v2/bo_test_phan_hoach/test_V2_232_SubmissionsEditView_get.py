"""V2-232 (SubmissionsEditView.get) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `is_htmx(request)` (header `HX-Request`), `get_htmx_target(request)` (header `HX-Target`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-232 (SubmissionsEditView.get) — Bộ test Phân hoạch
import pytest
from django.http import HttpResponse
from django.test import RequestFactory
from django.views.generic import UpdateView

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit


def test_V2_232_BB_01_htmx_table_content_renders_partial(monkeypatch):
    rf = RequestFactory()
    request = rf.get(
        "/ev/me/submissions/ABC/?sort=state",
        HTTP_HX_REQUEST="true",
        HTTP_HX_TARGET="table-content-1",
    )
    fake_obj = object()
    fake_table = object()
    captured = {}

    def fake_render(req, template_name, context):
        captured["req"] = req
        captured["template"] = template_name
        captured["context"] = context
        return HttpResponse("partial-table")

    monkeypatch.setattr(user_views, "render", fake_render)

    view = SubmissionsEditView()
    view.get_object = lambda: fake_obj
    view.__dict__["signup_table"] = fake_table

    response = view.get(request)

    assert view.object is fake_obj
    assert captured["req"] is request
    assert captured["template"] == "common/includes/table.html#table-content"
    assert captured["context"] == {"table": fake_table}
    assert response["HX-Push-Url"] == "/ev/me/submissions/ABC/?sort=state"
    assert response.content == b"partial-table"


def test_V2_232_BB_02_htmx_other_target_delegates_to_super(monkeypatch):
    rf = RequestFactory()
    request = rf.get(
        "/ev/me/submissions/ABC/",
        HTTP_HX_REQUEST="true",
        HTTP_HX_TARGET="sidebar",
    )
    super_resp = HttpResponse("full-page")
    monkeypatch.setattr(UpdateView, "get", lambda self, req, *a, **kw: super_resp)

    view = SubmissionsEditView()
    response = view.get(request)
    assert response is super_resp


def test_V2_232_BB_03_non_htmx_request_delegates_to_super(monkeypatch):
    rf = RequestFactory()
    request = rf.get(
        "/ev/me/submissions/ABC/",
        HTTP_HX_TARGET="table-content",
    )
    super_resp = HttpResponse("full-page")
    monkeypatch.setattr(UpdateView, "get", lambda self, req, *a, **kw: super_resp)

    view = SubmissionsEditView()
    response = view.get(request)
    assert response is super_resp
