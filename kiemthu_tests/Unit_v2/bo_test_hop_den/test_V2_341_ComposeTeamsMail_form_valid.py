"""V2-341 (ComposeTeamsMail.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.POST.get("action"), form (form.save())
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from django.test import RequestFactory

from pretalx.orga.views import mails as mails_views

from pretalx.orga.views.mails import ComposeMailBaseView, ComposeTeamsMail

pytestmark = pytest.mark.unit

def _make_view(post_data, success_url="/orga/mails/"):
    view = ComposeTeamsMail()
    view.request = RequestFactory().post("/orga/mails/teams/", data=post_data)
    view.get_success_url = lambda: success_url
    return view

def test_V2_341_BB_01_preview_delegates_to_super(monkeypatch):
    preview_resp = HttpResponse("preview")
    super_mock = MagicMock(return_value=preview_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(ComposeMailBaseView, "form_valid", super_mock)
    monkeypatch.setattr(mails_views.messages, "success", msg_mock)

    view = _make_view({"action": "preview"})
    form = MagicMock()

    result = view.form_valid(form)

    assert result is preview_resp
    super_mock.assert_called_once_with(form)
    form.save.assert_not_called()
    msg_mock.assert_not_called()

def test_V2_341_BB_02_send_saves_and_redirects_with_count(monkeypatch):
    msg_mock = MagicMock()
    monkeypatch.setattr(mails_views.messages, "success", msg_mock)

    view = _make_view({"action": "send"}, success_url="/orga/mails/")
    form = SimpleNamespace(save=MagicMock(return_value=["m1", "m2"]))

    result = view.form_valid(form)

    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "2 emails have been sent.")
    assert result.status_code == 302
    assert result.url == "/orga/mails/"

def test_V2_341_BB_03_missing_action_sends_zero_emails(monkeypatch):
    msg_mock = MagicMock()
    monkeypatch.setattr(mails_views.messages, "success", msg_mock)

    view = _make_view({}, success_url="/orga/mails/")
    form = SimpleNamespace(save=MagicMock(return_value=[]))

    result = view.form_valid(form)

    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "0 emails have been sent.")
    assert result.status_code == 302
    assert result.url == "/orga/mails/"
