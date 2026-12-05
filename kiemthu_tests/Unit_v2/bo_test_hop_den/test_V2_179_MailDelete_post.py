"""V2-179 (MailDelete.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `self.queryset` (số lượng mail `mail_count`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action_back_url
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.views import mails as mails_view
from pretalx.orga.views.mails import MailDelete

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch, count):
    err_mock = MagicMock()
    suc_mock = MagicMock()
    monkeypatch.setattr(mails_view.messages, "error", err_mock)
    monkeypatch.setattr(mails_view.messages, "success", suc_mock)
    mail_list = [SimpleNamespace(log_action=MagicMock(), delete=MagicMock()) for _ in range(count)]
    request = SimpleNamespace(user=SimpleNamespace(pk=1))
    view = SimpleNamespace(queryset=mail_list, action_back_url="/back/", request=request)
    return view, request, mail_list, err_mock, suc_mock

def test_V2_179_BB_04_boundary_zero_mails(monkeypatch):
    view, request, _, err_mock, suc_mock = _setup_bva(monkeypatch, 0)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    err_mock.assert_called_once()
    suc_mock.assert_not_called()

def test_V2_179_BB_05_near_boundary_one_mail(monkeypatch):
    view, request, mail_list, err_mock, suc_mock = _setup_bva(monkeypatch, 1)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    mail_list[0].delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")

def test_V2_179_BB_06_near_boundary_two_mails(monkeypatch):
    view, request, mail_list, err_mock, suc_mock = _setup_bva(monkeypatch, 2)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    for m in mail_list:
        m.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "2 emails have been discarded.")
