"""V2-085 (OutboxSend.single_send) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): get_send_mail_exceptions(request)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Truy vấn queued_mails.get(pk=...), mail.state, request.headers.get("HX-Request"), Truy vấn `queued_mails.get(pk=...)`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import OutboxSend

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _setup(monkeypatch, mail=None, missing=False, errors=(), headers=None):
    err_msgs = []
    ok_msgs = []
    sent = []

    monkeypatch.setattr(mails_views.messages, "error", lambda req, msg: err_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views.messages, "success", lambda req, msg: ok_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))
    monkeypatch.setattr(
        mails_views, "send_draft", lambda m, requestor=None: sent.append((m, requestor))
    )

    def fake_get(pk=None):
        if missing:
            raise QueuedMail.DoesNotExist()
        return mail

    user = SimpleNamespace(email="orga@example.com")
    event = SimpleNamespace(
        queued_mails=SimpleNamespace(get=fake_get),
        orga_urls=SimpleNamespace(outbox="/orga/outbox/"),
    )
    request = SimpleNamespace(event=event, user=user, headers=headers or {})
    view = SimpleNamespace(request=request, kwargs={"pk": 1})
    return view, request, err_msgs, ok_msgs, sent

def test_V2_085_BB_01_missing_mail_shows_error_and_redirects(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, missing=True)
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert len(err_msgs) == 1
    assert "does not exist" in err_msgs[0]
    assert sent == []

def test_V2_085_BB_02_already_sent_mail_shows_error(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.SENT)
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, mail=mail)
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert err_msgs == ["This email had been sent already."]
    assert sent == []

def test_V2_085_BB_03_send_exceptions_abort_sending(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    view, request, err_msgs, ok_msgs, sent = _setup(
        monkeypatch, mail=mail, errors=["Err 1", "Err 2"]
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert err_msgs == ["Err 1", "Err 2"]
    assert sent == []

def test_V2_085_BB_04_htmx_request_returns_200_with_trigger(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    view, request, err_msgs, ok_msgs, sent = _setup(
        monkeypatch, mail=mail, errors=[], headers={"HX-Request": "true"}
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 200
    assert resp["HX-Trigger"] == "updateSidebarCount"
    assert sent == [(mail, request.user)]
    assert err_msgs == []
    assert ok_msgs == []

def test_V2_085_BB_05_standard_request_sends_and_redirects(monkeypatch):
    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    view, request, err_msgs, ok_msgs, sent = _setup(
        monkeypatch, mail=mail, errors=[], headers={}
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    assert sent == [(mail, request.user)]
    assert ok_msgs == ["The email has been sent."]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch, errors):
    err_msgs = []
    ok_msgs = []
    sent = []

    monkeypatch.setattr(mails_views.messages, "error", lambda req, msg: err_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views.messages, "success", lambda req, msg: ok_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))
    monkeypatch.setattr(
        mails_views, "send_draft", lambda m, requestor=None: sent.append(m)
    )

    mail = SimpleNamespace(state=QueuedMailStates.DRAFT)
    event = SimpleNamespace(
        queued_mails=SimpleNamespace(get=lambda pk=None: mail),
        orga_urls=SimpleNamespace(outbox="/orga/outbox/"),
    )
    request = SimpleNamespace(event=event, user="U", headers={})
    view = SimpleNamespace(request=request, kwargs={"pk": 1})
    return view, request, err_msgs, ok_msgs, sent

def test_V2_085_BB_06_boundary_zero_errors(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup_bva(monkeypatch, errors=[])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == []
    assert len(sent) == 1
    assert ok_msgs == ["The email has been sent."]

def test_V2_085_BB_07_near_boundary_one_error(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup_bva(monkeypatch, errors=["Err 1"])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["Err 1"]
    assert sent == []

def test_V2_085_BB_08_near_boundary_two_errors(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup_bva(monkeypatch, errors=["Err 1", "Err 2"])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["Err 1", "Err 2"]
    assert sent == []
