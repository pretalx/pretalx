"""V2-085 (OutboxSend.single_send) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `get_send_mail_exceptions(request)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.mail.enums import QueuedMailStates
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import OutboxSend


def _setup(monkeypatch, errors):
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
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, errors=[])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == []
    assert len(sent) == 1
    assert ok_msgs == ["The email has been sent."]


def test_V2_085_BB_07_near_boundary_one_error(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, errors=["Err 1"])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["Err 1"]
    assert sent == []


def test_V2_085_BB_08_near_boundary_two_errors(monkeypatch):
    view, request, err_msgs, ok_msgs, sent = _setup(monkeypatch, errors=["Err 1", "Err 2"])
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["Err 1", "Err 2"]
    assert sent == []
