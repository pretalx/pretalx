"""V2-343 (TeamView.form_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action, request.POST.get("form")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from django.test import RequestFactory

from pretalx.common.views.generic import OrgaCRUDView

from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit

def test_V2_343_BB_01_update_and_invite_calls_invite_form_handler(monkeypatch):
    invite_resp = HttpResponse("invite-handled")
    super_mock = MagicMock()
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock(return_value=invite_resp)
    req = RequestFactory().post("/orga/organiser/teams/1/", data={"form": "invite"})

    result = view.form_handler(req)

    assert result is invite_resp
    view.invite_form_handler.assert_called_once_with(req)
    super_mock.assert_not_called()

def test_V2_343_BB_02_update_and_other_form_calls_super(monkeypatch):
    super_resp = HttpResponse("super-handled")
    super_mock = MagicMock(return_value=super_resp)
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock()
    req = RequestFactory().post("/orga/organiser/teams/1/", data={"form": "team"})

    result = view.form_handler(req, "a", pk=1)

    assert result is super_resp
    super_mock.assert_called_once_with(req, "a", pk=1)
    view.invite_form_handler.assert_not_called()

def test_V2_343_BB_03_create_action_even_with_invite_calls_super(monkeypatch):
    super_resp = HttpResponse("super-create")
    super_mock = MagicMock(return_value=super_resp)
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "create"
    view.invite_form_handler = MagicMock()
    req = RequestFactory().post("/orga/organiser/teams/new/", data={"form": "invite"})

    result = view.form_handler(req)

    assert result is super_resp
    super_mock.assert_called_once_with(req)
    view.invite_form_handler.assert_not_called()
