# V2-232 (SubmissionsEditView.get) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from django.views.generic import UpdateView

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit


def test_V2_232_C2_branch_L540_true_htmx_table_content(monkeypatch):
    """Nhánh L540→L541 (Đúng): is_htmx(request) và target bắt đầu bằng 'table-content'."""
    monkeypatch.setattr(user_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(user_views, "get_htmx_target", lambda req: "table-content")
    captured = {}

    def fake_render(req, template, ctx):
        captured["template"] = template
        captured["ctx"] = ctx
        return HttpResponse("ok")

    monkeypatch.setattr(user_views, "render", fake_render)

    request = SimpleNamespace(get_full_path=lambda: "/path/?p=1")
    fake_obj = object()
    fake_table = object()
    view = SubmissionsEditView()
    view.get_object = lambda: fake_obj
    view.__dict__["signup_table"] = fake_table

    resp = view.get(request)

    assert view.object is fake_obj
    assert captured == {
        "template": "common/includes/table.html#table-content",
        "ctx": {"table": fake_table},
    }
    assert resp["HX-Push-Url"] == "/path/?p=1"


def test_V2_232_C2_branch_L540_false_not_htmx_or_wrong_target(monkeypatch):
    """Nhánh L540→L549 (Sai): không phải HTMX (hoặc target không khớp) -> gọi super().get."""
    monkeypatch.setattr(user_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(user_views, "get_htmx_target", lambda req: "table-content")
    super_resp = HttpResponse("super")
    monkeypatch.setattr(UpdateView, "get", lambda self, req, *a, **kw: super_resp)

    request = SimpleNamespace(get_full_path=lambda: "/path/")
    view = SubmissionsEditView()

    assert view.get(request) is super_resp
