"""V2-179 (MailDelete.post) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.queryset` (số lượng mail `mail_count`), `self.action_back_url` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import mails as mails_view
from pretalx.orga.views.mails import MailDelete


def _make_mail():
    return SimpleNamespace(log_action=MagicMock(), delete=MagicMock())


def _setup(monkeypatch, mail_list, back_url="/orga/mails/"):
    err_mock = MagicMock()
    suc_mock = MagicMock()
    monkeypatch.setattr(mails_view.messages, "error", err_mock)
    monkeypatch.setattr(mails_view.messages, "success", suc_mock)
    user = SimpleNamespace(pk=1)
    request = SimpleNamespace(user=user)
    view = SimpleNamespace(queryset=mail_list, action_back_url=back_url, request=request)
    return view, request, user, err_mock, suc_mock


def test_V2_179_BB_01_empty_queryset_shows_error_and_redirects(monkeypatch):
    view, request, _, err_mock, suc_mock = _setup(monkeypatch, [])

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/mails/"
    err_mock.assert_called_once()
    assert "does not exist" in str(err_mock.call_args[0][1])
    suc_mock.assert_not_called()


def test_V2_179_BB_02_single_mail_deletes_and_shows_singular_success(monkeypatch):
    m1 = _make_mail()
    view, request, user, err_mock, suc_mock = _setup(monkeypatch, [m1])

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/mails/"
    m1.log_action.assert_called_once_with("pretalx.mail.delete", person=user, orga=True)
    m1.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")


def test_V2_179_BB_03_multiple_mails_delete_all_and_show_plural_success(monkeypatch):
    m1, m2, m3 = _make_mail(), _make_mail(), _make_mail()
    view, request, user, err_mock, suc_mock = _setup(monkeypatch, [m1, m2, m3])

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/mails/"
    for m in (m1, m2, m3):
        m.log_action.assert_called_once_with("pretalx.mail.delete", person=user, orga=True)
        m.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "3 emails have been discarded.")
