"""V2-179 (MailDelete.post) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.queryset` (số lượng mail `mail_count`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import mails as mails_view
from pretalx.orga.views.mails import MailDelete


def _setup(monkeypatch, count):
    err_mock = MagicMock()
    suc_mock = MagicMock()
    monkeypatch.setattr(mails_view.messages, "error", err_mock)
    monkeypatch.setattr(mails_view.messages, "success", suc_mock)
    mail_list = [SimpleNamespace(log_action=MagicMock(), delete=MagicMock()) for _ in range(count)]
    request = SimpleNamespace(user=SimpleNamespace(pk=1))
    view = SimpleNamespace(queryset=mail_list, action_back_url="/back/", request=request)
    return view, request, mail_list, err_mock, suc_mock


def test_V2_179_BB_04_boundary_zero_mails(monkeypatch):
    view, request, _, err_mock, suc_mock = _setup(monkeypatch, 0)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    err_mock.assert_called_once()
    suc_mock.assert_not_called()


def test_V2_179_BB_05_near_boundary_one_mail(monkeypatch):
    view, request, mail_list, err_mock, suc_mock = _setup(monkeypatch, 1)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    mail_list[0].delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")


def test_V2_179_BB_06_near_boundary_two_mails(monkeypatch):
    view, request, mail_list, err_mock, suc_mock = _setup(monkeypatch, 2)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    for m in mail_list:
        m.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "2 emails have been discarded.")
