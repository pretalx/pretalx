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
    request = SimpleNamespace(user=SimpleNamespace(pk=7))
    view = SimpleNamespace(queryset=mail_list, action_back_url="/orga/outbox/", request=request)
    return view, request, mail_list, err_mock, suc_mock


def test_V2_179_C2_01_empty_mails_true_branch(monkeypatch):
    """Phủ nhánh L253→L254 (True): mails rỗng báo lỗi và redirect."""
    view, request, _, err_mock, suc_mock = _setup(monkeypatch, 0)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    err_mock.assert_called_once()
    suc_mock.assert_not_called()


def test_V2_179_C2_02_one_mail_loop_enter_and_exit(monkeypatch):
    """Phủ nhánh L253→L261 (False), L261→L262 (lặp 1 lần), L261→L265 (thoát vòng lặp)."""
    view, request, mail_list, err_mock, suc_mock = _setup(monkeypatch, 1)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    mail_list[0].log_action.assert_called_once_with(
        "pretalx.mail.delete", person=request.user, orga=True
    )
    mail_list[0].delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")


def test_V2_179_C2_03_two_mails_loop_multiple_iterations(monkeypatch):
    """Phủ vòng lặp 2 lần (L261→L262→L261→L262→L265)."""
    view, request, mail_list, _, suc_mock = _setup(monkeypatch, 2)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    for m in mail_list:
        m.log_action.assert_called_once_with("pretalx.mail.delete", person=request.user, orga=True)
        m.delete.assert_called_once()
    suc_mock.assert_called_once_with(request, "2 emails have been discarded.")
