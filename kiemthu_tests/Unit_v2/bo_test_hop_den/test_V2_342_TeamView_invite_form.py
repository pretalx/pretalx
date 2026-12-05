"""V2-342 (TeamView.invite_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action, self.object, self.request.method, self.request.POST.get("form")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.test import RequestFactory

from pretalx.orga.views import organiser as organiser_views

from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit

def _make_view(action, obj, request):
    view = TeamView()
    view.action = action
    view.object = obj
    view.request = request
    return view

def test_V2_342_BB_01_action_not_update_or_detail_returns_none(monkeypatch):
    form_cls = MagicMock()
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    req = RequestFactory().get("/orga/organiser/teams/new/")
    view = _make_view("create", SimpleNamespace(pk=1), req)

    assert view.invite_form is None
    form_cls.assert_not_called()

def test_V2_342_BB_02_missing_object_returns_none(monkeypatch):
    form_cls = MagicMock()
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    req = RequestFactory().get("/orga/organiser/teams/1/")
    view = _make_view("update", None, req)

    assert view.invite_form is None
    form_cls.assert_not_called()

def test_V2_342_BB_03_update_post_invite_returns_bound_form(monkeypatch):
    sentinel = object()
    form_cls = MagicMock(return_value=sentinel)
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    req = RequestFactory().post(
        "/orga/organiser/teams/1/", data={"form": "invite", "invite-email": "a@b.com"}
    )
    view = _make_view("update", SimpleNamespace(pk=1), req)

    result = view.invite_form

    assert result is sentinel
    form_cls.assert_called_once_with(req.POST, prefix="invite")

def test_V2_342_BB_04_detail_get_returns_unbound_form(monkeypatch):
    sentinel = object()
    form_cls = MagicMock(return_value=sentinel)
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    req = RequestFactory().get("/orga/organiser/teams/1/")
    view = _make_view("detail", SimpleNamespace(pk=1), req)

    result = view.invite_form

    assert result is sentinel
    form_cls.assert_called_once_with(None, prefix="invite")

def test_V2_342_BB_05_update_post_other_form_returns_unbound_form(monkeypatch):
    sentinel = object()
    form_cls = MagicMock(return_value=sentinel)
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    req = RequestFactory().post("/orga/organiser/teams/1/", data={"form": "team"})
    view = _make_view("update", SimpleNamespace(pk=1), req)

    result = view.invite_form

    assert result is sentinel
    form_cls.assert_called_once_with(None, prefix="invite")
